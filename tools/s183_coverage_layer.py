"""Live-only vitamin C references. The frozen router rechecks every new row."""
from __future__ import annotations

from collections import defaultdict
import csv
from decimal import Decimal
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
GROUP_MAP = ROOT / "reports/final/coverage/bognar_group_map_v1.csv"
DEFAULT = frozenset({"last_heat_step", "alias", "group"})
FEATURES = DEFAULT | {"salt_warn"}
USDA = "USDA-RETN-R6"
BOGNAR = "BOGNAR-2002"
VITC = "SVAR-000009"
BOGNAR_VITC = "SVAR-000215"
GROUPS = {
    "roots_tubers_bulbs": "root, tuber and bulb vegetables",
    "stem_flower_fruit_seed": "stem, flower, fruit, corn and seed vegetables",
    "leafy": "leafy vegetables",
}
GROUP_PROCESSES = {
    "boil": "boil", "steam": "steam", "stew": "stew", "simmer": "stew", "braise": "stew",
    "fry": "fry in pan", "pan-fry": "fry in pan", "sauté": "fry in pan", "deep-fry": "deep fry",
    "bake": "bake in oven", "roast": "bake in oven",
}
USDA_WORDS = {"bake": r"\bBAKED\b", "boil": r"\b(?:BOILED|BLD)\b",
              "fry": r"\bFRIED\b", "broil": r"\bBROILED\b"}
EDIBLE = "FOOD_EDIBLE_PART"
WHOLE_DISH = "TOTAL_DISH_INCL_COOKING_LIQUID"
SALT_ONLY = "COMPOSITION_UNCONFIRMED_IN_SOURCE:SALT"
SALT_NOTE = "The measurement did not record salt in the cooking water; salted water may differ."
BASIS_NOTE = "Bognár reports true retention. USDA TR/AR factors share the percent scale but can use a different basis."
HARD_BLOCKS = frozenset({
    "PRIOR_PROCESS_CONTEXT", "MERGED_LOT_CONTEXT", "PRIOR_PROCESS_UNRESOLVED",
    "LOT_CONTEXT_UNKNOWN", "TARGET_ABSENT", "NO_LINKED_INGREDIENT",
})
_SALTED_WATER = re.compile(r"\bsalted\s+(?:cooking\s+)?water\b", re.I)
_SKIN_CONTEXT = re.compile(r"\bin\s+(?:their|its|the)\s+skins?\b", re.I)


def flags(value):
    if value is None:
        return DEFAULT
    if value == "off":
        return frozenset()
    if value == "all":
        return FEATURES
    enabled = frozenset(part.strip() for part in value.split(","))
    if enabled - FEATURES:
        raise ValueError("CS_COVERAGE expects off, all, or a comma-separated list of coverage features")
    return enabled


def cell(state, block, field):
    return (state[block].get(field) or {}).get("v")


def process(state):
    return (cell(state, "G", "process") or " ").partition(" ")[2]


def misses(state):
    y = state["Y"]
    return ((y.get("vitc_evidence") or {}).get("u") == "NO_EVIDENCE_ROW"
            and cell(state, "Y", "vitc_route") == "UNKNOWN"
            and not HARD_BLOCKS.intersection(cell(state, "Y", "vitc_frozen_reasons") or ())
            and (y.get("vitc_route") or {}).get("b") in {
                "ROUTER_0.4.1", "COMPOSITION_NO_STATED_DIFFERENCE", SALT_ONLY,
                "COMPOSITION_UNCONFIRMED_IN_SOURCE:LIPID", "COMPOSITION_UNCONFIRMED_IN_SOURCE:SALT+LIPID",
            })


def last_heat(states, latest, text):
    food = states[latest]["food_id"]
    if not misses(states[latest]):
        return latest, None
    idx = next((i for i in range(latest, -1, -1)
                if states[i]["food_id"] == food and cell(states[i], "G", "is_heat_step") is True), latest)
    if idx == latest:
        return latest, None
    trailing = [s for s in states[idx + 1:latest + 1] if s["food_id"] == food]
    # Select the earlier heat only for known end-of-step handling. A real peel or a new mixture can change the answer.
    if all(process(s) == "drain" and misses(s) and cell(s, "G", "event_kind") == "TRANSFORM"
           for s in trailing):
        return idx, "drained"
    if (len(trailing) == 1 and process(states[idx]) == "bake" and process(trailing[0]) == "peel"
            and trailing[0]["action"].casefold() in {"skin", "skins"} and _SKIN_CONTEXT.search(text)):
        return idx, "skin_on"
    return latest, None


def retention(row):
    return (row.get("derived") or {}).get("retention_factor") or {}


def value_string(row):
    factor = retention(row)
    if row["source_family_id"] == USDA:
        return f'{factor["value"]}%'
    percent = format(Decimal(str(factor["value"])).scaleb(2), "f")
    return (percent if "." in percent else percent + ".0") + "%"


class CoverageLayer:
    def __init__(self, builder, enabled):
        self.builder = builder
        self.enabled = enabled
        self.usda = defaultdict(list)
        self.group_rows = defaultdict(list)
        self.group_aliases = {}
        if "group" in enabled:
            with GROUP_MAP.open(newline="", encoding="utf-8") as stream:
                self.group_aliases = {row["food_alias"]: row["bognar_group_key"] for row in csv.DictReader(stream)}
        for row in builder.evd.values():
            factor = retention(row)
            if row["status"] != "ACTIVE" or factor.get("status") != "MEASURED" or factor.get("value") is None:
                continue
            matrix, method, target = row["matrix"], row["process"], row["target"]
            source = row["source_family_id"]
            if (source == USDA and target.get("state_variable_id") == VITC and factor.get("unit") == "%"
                    and matrix.get("ingredient_id")):
                self.usda[matrix["ingredient_id"]].append(row)
            if (source == BOGNAR and "group" in enabled and target.get("state_variable_id") == BOGNAR_VITC
                    and target.get("basis") == "TRUE_RETENTION" and factor.get("unit") == "fraction"
                    and method["modifiers"].get("estimated") is False):
                group = next((key for key, label in GROUPS.items()
                              if matrix["raw_name"].partition(", such as")[0].removesuffix(" -") == label), None)
                if group:
                    self.group_rows[group, method["raw_name"], method["modifiers"].get("portion")].append(row)

    def _usda_alias(self, state):
        kind = process(state)
        if kind == "grill":
            if not re.match(r"(?:grill|broil)\b", state["action"], re.I):
                return []
            kind = "broil"
        pattern = USDA_WORDS.get(kind)
        if not pattern:
            return []
        # Exact ledger matrix through the canonical ingredient ID. Disallow sequential methods and specific
        # preparation variants when the query does not establish them.
        return [row for row in self.usda[state["food_id"]]
                if not row["matrix"].get("initial_state")
                and not row["process"].get("modifiers")
                and len(row["process"].get("steps") or ()) == 1
                and kind in row["process"]["steps"][0].split("|")
                and re.search(pattern, row["process"]["raw_name"], re.I)]

    def _group(self, state, preparation):
        group = self.group_aliases.get(state["food"].casefold())
        method = GROUP_PROCESSES.get(process(state))
        if group not in GROUPS or not method:
            return None, [], None
        portion = EDIBLE if preparation == "drained" or "fry" in method else WHOLE_DISH
        rows = self.group_rows[group, method, portion]
        return group, rows, portion

    def _route_row(self, row, state, recipe):
        """Inject one candidate into the frozen applicability path, then reuse composition matching."""
        method = row["process"]
        if process(state) == "grill" and "broil" in (method.get("steps") or [""])[0].split("|"):
            # FRIED/BROILED is an explicit alternative. Score only the broil arm for lipid context.
            matched_row = {**row, "process": {**method, "raw_name": "BROILED"}}
        else:
            matched_row = row
        pid = cell(state, "G", "process").split()[0]
        linked = {**matched_row, "matrix": {**row["matrix"], "ingredient_id": state["food_id"]},
                  "process": {**matched_row["process"], "process_id": pid},
                  "target": {**row["target"], "state_variable_id": VITC}}
        env = {**self.builder.env, "index": self.builder.RD.EvidenceIndex.from_rows([linked])}
        routed = self.builder.RD.route_text(recipe, target_svar=VITC, rung=self.builder.rung,
                                            schema=self.builder.schema, **env)["items"]
        raw = next((item for item in routed if item["event_id"] == state["event_id"]
                    and item["ingredient_id"] == state["food_id"]), None)
        if raw is None or raw["route"] != "DIRECT" or not raw["evidence"]:
            return None
        from culinarystate.composition.router_v12 import composition_route

        ctx = state["C"]
        if _SALTED_WATER.search(recipe):
            ctx = {**ctx, "salt_present": {"v": True, "b": "EXPLICIT_SALTED_WATER"}}
        checked = composition_route(raw, ctx, {row["id"]: matched_row})
        warn = ("salt_warn" in self.enabled and checked["route"] == "UNKNOWN"
                and checked["composition_reasons"] == [SALT_ONLY])
        return (checked["composition_compat"], warn) if checked["route"] == "DIRECT" or warn else None

    def apply(self, states, latest, recipe):
        idx, prep = last_heat(states, latest, recipe) if "last_heat_step" in self.enabled else (latest, None)
        state = states[idx]
        if cell(state, "G", "heat_steps_so_far") != 1 or cell(state, "G", "is_heat_step") is not True:
            return latest, states[latest], {}
        y = state["Y"]
        group = portion = None
        notes = []
        if prep and cell(state, "Y", "vitc_route") == "DIRECT":
            ids = {s.split("=")[0] for s in cell(state, "Y", "vitc_evidence")}
            rows = [row for row in self.usda[state["food_id"]] if row["id"] in ids and
                    ((prep == "drained" and "drain" in row["process"].get("steps", ()))
                     or (prep == "skin_on" and row["process"]["modifiers"].get("skin") == "ON"))]
            notes.append("The cited row describes the stated drainage or skin-on preparation at the last heating step.")
        elif "salt_warn" in self.enabled and (y.get("vitc_route") or {}).get("b") == SALT_ONLY and not misses(state):
            ids = cell(state, "Y", "vitc_evidence") or ()
            rows = [row for row in self.usda[state["food_id"]] if row["id"] in ids]
        elif misses(state):
            rows = self._usda_alias(state) if "alias" in self.enabled and not prep else []
            if rows and process(state) == "grill" and re.match(r"grill\b", state["action"], re.I):
                notes.append("This uses the USDA broiled reference as a proxy for grilling.")
            if not rows:
                group, rows, portion = self._group(state, prep)
        else:
            return latest, states[latest], {}
        # Multiple rows that differ in value are not interchangeable.
        if not rows or len({value_string(row) for row in rows}) != 1:
            return latest, states[latest], {}
        row = min(rows, key=lambda item: item["id"])
        checked = self._route_row(row, state, recipe)
        if checked is None:
            return latest, states[latest], {}
        compat, salt_warn = checked
        details = {"source_basis": row["target"]["basis"]}
        if group:
            label = GROUPS[group]
            notes.extend([
                f'This value was reported for a group of vegetables ("{label}"), not for {state["food"]} specifically.',
                ("The reference includes the cooking liquid and does not quantify retention in the solid food alone."
                 if portion == WHOLE_DISH else "The reference covers the edible portion."),
                BASIS_NOTE,
            ])
            details.update(evidence_scope="GROUP", group_label=label, evidence_portion=portion)
        if salt_warn:
            notes.append(SALT_NOTE)
        output_state = {**state, "Y": {
            **y, "vitc_route": {"v": "DIRECT", "b": "LIVE_COVERAGE_REFERENCE"},
            "vitc_evidence": {"v": [f'{row["id"]}={value_string(row)}'], "b": "APPLIED"},
            "vitc_compat": {"v": compat, "b": "D-122_AXIS_TABLE"},
        }}
        details["coverage_notes"] = notes
        return idx, output_state, details


def final_answer(packet, template):
    """Give group values deterministic wording and keep caveats on all answer paths."""
    if packet.get("evidence_scope") == "GROUP":
        eid, value = packet["evidence_values"][0].split("=", 1)
        template = f"The Bognár group reference for vitamin C retention is {value} [{eid}]."
    return " ".join([template, *packet.get("coverage_notes", [])])

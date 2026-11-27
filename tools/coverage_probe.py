"""Record deterministic nutrient evidence from the loopback analysis endpoint."""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
from http.server import ThreadingHTTPServer
import json
from pathlib import Path
import re
from time import perf_counter
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
COVERAGE = ROOT / "reports/final/coverage"


def serve(port):
    from s182_live_rag_server import RateLimit, _load_engine_module, make_handler

    class NoModel:
        model = "analysis-only"

        def __call__(self, prompt):
            raise AssertionError("The coverage probe cannot call a model.")

    lr = _load_engine_module()
    start = perf_counter()
    engine = lr.LiveEngine.load()
    parent = make_handler(lr, engine, NoModel(), RateLimit(500), round(perf_counter() - start, 1))

    class AnalysisOnly(parent):
        def do_POST(self):
            if self.path == "/api/analyse":
                super().do_POST()
            else:
                self._send(404, {"error": "analysis-only server"})

    with ThreadingHTTPServer(("127.0.0.1", port), AnalysisOnly) as server:
        print(f"Coverage analysis on loopback port {port}", flush=True)
        server.serve_forever()


def cases(presets):
    if not presets:
        return json.loads((COVERAGE / "recipes_40.json").read_text())
    text = (ROOT / "web/src/components/live/presets.ts").read_text()
    rows = [{"id": f"preset-{i}", "recipe": recipe, "question": question}
            for i, (recipe, question) in enumerate(
                re.findall(r'text: "([^"]+)",\s*question: "([^"]+)"', text), 1)]
    if len(rows) != 4:
        raise ValueError("Expected the four presentation presets.")
    return rows


def normalized(response):
    # Keep every deterministic response field; wall-clock timing changes between calls.
    out = {k: v for k, v in response.items() if k != "timing_ms"}
    out["pipeline"] = [{k: v for k, v in step.items() if k != "ms"} for step in out["pipeline"]]
    return json.dumps(out, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()


def probe(port, rows, output):
    results = []
    for case in rows:
        body = json.dumps({"question": case["question"], "recipe_text": case["recipe"],
                           "self_written": False}).encode()
        req = Request(f"http://127.0.0.1:{port}/api/analyse", data=body,
                      headers={"Content-Type": "application/json"})
        with urlopen(req, timeout=60) as connection:
            res = json.load(connection)
        system = res["system"]
        packet = system.get("packet") or {}
        route = system.get("route")
        near = packet.get("near_evidence_ids", [])
        cited = packet.get("evidence_ids", [])
        unknown = packet.get("unknown_reasons", {})
        if route == "DIRECT" and cited:
            outcome = "DIRECT"
        elif near:
            outcome = "REJECTED"
        elif "NO_EVIDENCE_ROW" in unknown.values() or not packet:
            outcome = "NO_ROW"
        else:
            outcome = "OTHER_UNKNOWN"
        result = {
            "id": case["id"], "food": res["parsed"]["food"], "route": route, "outcome": outcome,
            "step": packet.get("step"), "cited": cited, "near": near,
            "values": packet.get("evidence_values", []), "reasons": unknown,
            "caveats": packet.get("required_caveats", []), "scope": system.get("evidence_scope"),
            "group_label": system.get("group_label"), "answer": system["final"],
            "response_sha256_excluding_timing": hashlib.sha256(normalized(res)).hexdigest(),
        }
        results.append(result)
        print(f'{case["id"]} | {case["recipe"]} | {route} | {",".join(near)} | {",".join(cited)} | {unknown}', flush=True)
    totals = dict(Counter(row["outcome"] for row in results))
    print(json.dumps(totals, sort_keys=True))
    output.write_text(json.dumps({"totals": totals, "cases": results}, ensure_ascii=False, indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8770)
    parser.add_argument("--serve", action="store_true")
    parser.add_argument("--presets", action="store_true")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if args.serve:
        serve(args.port)
    elif args.out:
        probe(args.port, cases(args.presets), args.out)
    else:
        parser.error("--out is required for a probe")


if __name__ == "__main__":
    main()

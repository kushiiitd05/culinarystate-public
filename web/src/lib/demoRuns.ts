import { createHash } from "node:crypto";
import { readFileSync } from "node:fs";
import { join } from "node:path";
import type { Route } from "./types";

export type DemoStage = { id: string; label: string; status: string; detail: string; ms: number | null };
export type DemoFact = { step: number; field: string; claimed: string; actual: string; ok: boolean };
export type DemoRun = {
  run: number; run_file: string; date: string; commit: string;
  system_answer: string; system_used_template: boolean; plain_answer: string; verifier_outcome: string;
  pipeline: DemoStage[];
  state_facts?: DemoFact[]; trace_check?: string; plain_implied_range_pct?: [number, number];
};
export type UsdaRow = { line: number; row: string; value_pct: number };
export type DemoProof =
  | { kind: "USDA_ROW"; rows: UsdaRow[]; reference: string; note?: string; ledger_row_not_cited_by_system?: UsdaRow }
  | { kind: "STATE_TRACE"; note: string };
export type DemoPick = {
  slug: string; pick_number: number; question_type: string; label: string; recipe: string; question: string;
  mode: string; route: Route | null; evidence_ids: string[]; near_evidence_ids: string[]; router_reason: string | null;
  proof: DemoProof; limit_line: string; wording: { headline: string; read: string }; runs: DemoRun[];
};
export type DemoRuns = {
  kind: string; signed: boolean; signed_note: string; headline: string; labels: string[]; model: string;
  generated_at: string; source: string; saved_runs_total: number; reference: string; picks: DemoPick[];
};

// Server only (static render): the file is read once at build time and its sha256 is shown on the page.
export function loadDemoRuns(): { data: DemoRuns; sha256: string; bytes: number } {
  const raw = readFileSync(join(process.cwd(), "public", "demo", "demo_runs.json"));
  return { data: JSON.parse(raw.toString("utf-8")) as DemoRuns, sha256: createHash("sha256").update(raw).digest("hex"), bytes: raw.length };
}

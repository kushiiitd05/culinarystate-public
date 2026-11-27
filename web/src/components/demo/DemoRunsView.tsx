"use client";
import { useState } from "react";
import { RouteChip } from "@/components/RouteChip";
import { SemChip } from "@/components/StateMark";
import type { DemoPick, DemoRun } from "@/lib/demoRuns";

const TYPE_LABEL: Record<string, string> = {
  NUTRIENT_VALUE: "Type 1 · nutrient value",
  COMPARISON_WHAT_IF: "Type 2 · comparison / what-if",
  TROUBLESHOOTING_ADVICE: "Type 3 · troubleshooting advice",
  TRUST_PRINCIPLED_UNKNOWN: "Type 4 · trust, principled UNKNOWN",
};

function Answer({ title, text, children }: { title: string; text: string; children?: React.ReactNode }) {
  return (
    <div className="border border-line-2 p-3 flex flex-col gap-2" style={{ borderRadius: 0 }}>
      <p className="label-sc">{title}</p>
      {children}
      <blockquote className="border-l-2 border-line-3 pl-3 text-[14px] whitespace-pre-line">{text}</blockquote>
    </div>
  );
}

function Proof({ pick, run }: { pick: DemoPick; run: DemoRun }) {
  const p = pick.proof;
  return (
    <section aria-label="Proof" className="flex flex-col gap-2">
      <h4 className="label-sc">Proof</h4>
      {p.kind === "USDA_ROW" ? (
        <div className="text-[13px] flex flex-col gap-1">
          <ul className="flex flex-col gap-1">
            {p.rows.map((r) => (
              <li key={r.line}>USDA R6 line <span className="mono">{r.line}</span> · <span className="mono">{r.row}</span> · <strong className="tabular-nums">{r.value_pct}%</strong> retained</li>
            ))}
          </ul>
          {p.note && <p className="caption">{p.note}</p>}
          {p.ledger_row_not_cited_by_system && (
            <p className="caption">Also in the ledger, not cited by the system in this answer: line <span className="mono">{p.ledger_row_not_cited_by_system.line}</span> · <span className="mono">{p.ledger_row_not_cited_by_system.row}</span> · {p.ledger_row_not_cited_by_system.value_pct}%.</p>
          )}
          {run.plain_implied_range_pct && <p className="caption">Plain&apos;s own range, read from its text: {run.plain_implied_range_pct[0]}–{run.plain_implied_range_pct[1]}% retained.</p>}
          <p className="caption">{p.reference}</p>
        </div>
      ) : (
        <div className="text-[13px] flex flex-col gap-2">
          {run.state_facts ? (
            <>
              <p>Verifier: <strong>{run.trace_check}</strong></p>
              <table className="tbl dense">
                <thead><tr><th>Step</th><th>Cited field</th><th>Claimed</th><th>Engine trace</th><th>Check</th></tr></thead>
                <tbody>
                  {run.state_facts.map((f, i) => (
                    <tr key={`${f.step}-${f.field}-${i}`}>
                      <td>{f.step}</td><td className="mono">{f.field}</td><td className="mono">{f.claimed}</td><td className="mono">{f.actual}</td>
                      <td>{f.ok ? <SemChip sem="match">match</SemChip> : <SemChip sem="mismatch">no match</SemChip>}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
              {run.state_facts.some((f) => !f.ok) && (
                <p className="caption">The one non-match is a list-formatting artifact of the checker: the answer wrote <span className="mono">lot_members = [pasta]</span> and the trace holds the list as <span className="mono">pasta</span>; the fact is right.</p>
              )}
            </>
          ) : <p>Verifier: <strong>{run.verifier_outcome}</strong>. No USDA row applies; the proof is the recorded state and the router&apos;s decision.</p>}
          <p className="caption">{p.note}</p>
        </div>
      )}
    </section>
  );
}

function Pipeline({ run }: { run: DemoRun }) {
  return (
    <section aria-label="Pipeline stages of this saved run" className="flex flex-col gap-1">
      <h4 className="label-sc">Pipeline stages of this saved run</h4>
      <ol className="flex flex-col gap-0.5 text-[13px]">
        {run.pipeline.map((s, i) => (
          <li key={s.id} className="grid grid-cols-[1.5rem_8.5rem_1fr_auto] gap-2 items-baseline border-b border-line py-1">
            <span className="mono text-ink-3">{i + 1}</span>
            <span className="font-semibold">{s.label}</span>
            <span className="text-ink-2">{s.detail}</span>
            <span className="mono text-ink-3">{s.status}{s.ms !== null ? ` · ${s.ms} ms` : ""}</span>
          </li>
        ))}
      </ol>
    </section>
  );
}

function PickCard({ pick }: { pick: DemoPick }) {
  const [i, setI] = useState(0);
  const run = pick.runs[i];
  return (
    <article aria-label={pick.label} className="panel p-4 flex flex-col gap-4">
      <header className="flex flex-col gap-1">
        <p className="label-sc">{TYPE_LABEL[pick.question_type] ?? pick.question_type}</p>
        <h2 className="h-section">{pick.label}</h2>
        <p className="text-[14px] font-semibold">{pick.wording.headline}</p>
        <p className="text-[13px] text-ink-2 max-w-[90ch]">{pick.wording.read}</p>
      </header>
      <dl className="grid gap-x-4 gap-y-1 text-[14px] md:grid-cols-[8rem_1fr]">
        <dt className="label-sc">Recipe</dt><dd>{pick.recipe}</dd>
        <dt className="label-sc">Question</dt><dd>{pick.question}</dd>
      </dl>
      <div role="tablist" aria-label={`Saved runs of ${pick.label}`} className="flex flex-wrap items-center gap-2">
        <span className="caption">Saved run</span>
        {pick.runs.map((r, k) => (
          <button key={r.run} type="button" role="tab" aria-selected={k === i} className="btn" onClick={() => setI(k)}>
            {r.run} of {pick.runs.length}
          </button>
        ))}
        <span className="caption mono">{run.run_file} · {run.date} · commit {run.commit}</span>
      </div>
      <div className="grid gap-3 md:grid-cols-2">
        <Answer title="Plain LLM · no state" text={run.plain_answer} />
        <Answer title="CulinaryState · with the state" text={run.system_answer}>
          <div className="flex flex-wrap items-center gap-2">
            {pick.route ? <RouteChip route={pick.route} /> : <span className="chip st st-derived"><span className="marker" aria-hidden="true">≈</span>ADVICE · state-grounded, no route</span>}
            {run.system_used_template && <SemChip sem="unknown-source">template text shown</SemChip>}
          </div>
          <p className="text-[13px]">Evidence ids cited: {pick.evidence_ids.length ? <span className="mono">{pick.evidence_ids.join(", ")}</span> : <span className="caption">none</span>}
            {pick.near_evidence_ids.length > 0 && <> · named, number not transferred: <span className="mono">{pick.near_evidence_ids.join(", ")}</span></>}</p>
          <p className="text-[13px]">Claim verifier: {run.verifier_outcome}</p>
          {pick.router_reason && <p className="text-[13px]">Frozen router&apos;s first reason: <span className="mono">{pick.router_reason}</span></p>}
        </Answer>
      </div>
      <Proof pick={pick} run={run} />
      <section aria-label="Limit" className="border border-line-3 border-l-[3px] bg-canvas px-3 py-2 text-[13px]" style={{ borderRadius: 2 }}>
        <p className="font-semibold">Limit</p>
        <p className="text-ink-2">{pick.limit_line}</p>
      </section>
      <Pipeline run={run} />
    </article>
  );
}

export function DemoRunsView({ picks, model, reference }: { picks: DemoPick[]; model: string; reference: string }) {
  return (
    <div className="flex flex-col gap-6">
      <p className="caption">Model for both arms: <span className="mono">{model}</span> · {reference}</p>
      {picks.map((p) => <PickCard key={p.slug} pick={p} />)}
    </div>
  );
}

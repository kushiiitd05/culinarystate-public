import type { Metadata } from "next";
import { DemoRunsView } from "@/components/demo/DemoRunsView";
import { Note } from "@/components/Note";
import { loadDemoRuns } from "@/lib/demoRuns";

export const metadata: Metadata = { title: "Demo runs" };

export default function DemoPage() {
  const { data, sha256, bytes } = loadDemoRuns();
  return (
    <div className="px-4 pt-4 pb-10 flex flex-col gap-4 max-w-[1240px] mx-auto">
      <h1 className="h-display2">Demo runs</h1>
      <p className="mono" role="note">{data.headline}</p>
      <p className="prose-body text-ink-2">
        Four question types, each asked of the same hosted model twice over: once plainly, and once through CulinaryState, which
        first reads the recipe into a cooking state and lets the engine decide what may be said. The text below is the saved output,
        word for word. Nothing on this page is generated at view time.
      </p>
      <Note title="Not part of the signed snapshot">
        The badge above verifies the Explorer snapshot used by Lab, Compare and Method. The data behind this page,{" "}
        <span className="mono">/demo/demo_runs.json</span> ({bytes.toLocaleString("en-GB")} bytes, sha256{" "}
        <span className="mono break-all">{sha256}</span>), is <strong>not</strong> covered by that signature and is served unsigned.
        Recipes are self-written; the only external references are public Wikibooks pages and the USDA retention table.
      </Note>
      <DemoRunsView picks={data.picks} model={data.model} reference={data.reference} />
    </div>
  );
}

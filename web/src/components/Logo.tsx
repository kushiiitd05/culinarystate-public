// Wordmark: the CulinaryState pot mark (a step track filling from empty to known) beside the name.
// Same artwork as reports/final/brand/logo_mark.svg, themed with site tokens.
export function Glyph({ size = 22 }: { size?: number }) {
  return (
    <svg width={size} height={size} viewBox="40 120 432 340" aria-hidden="true" focusable="false">
      <g fill="none" stroke="currentColor" strokeWidth="34" strokeLinecap="round" strokeLinejoin="round">
        <line x1="58" y1="170" x2="454" y2="170" />
        <path d="M104 170 V334 Q104 436 206 436 H306 Q408 436 408 334 V170" />
      </g>
      <line x1="170" y1="306" x2="342" y2="306" stroke="var(--cs-brand)" strokeWidth="12" />
      <circle cx="170" cy="306" r="30" fill="var(--cs-canvas)" stroke="var(--cs-brand)" strokeWidth="12" />
      <circle cx="256" cy="306" r="30" fill="var(--cs-canvas)" stroke="var(--cs-brand)" strokeWidth="12" />
      <path d="M256 276 A30 30 0 0 0 256 336 Z" fill="var(--cs-brand)" />
      <circle cx="342" cy="306" r="36" fill="var(--cs-brand)" />
    </svg>
  );
}
export function Logo({ size = 22 }: { size?: number }) {
  return (
    <span className="inline-flex items-center gap-2 text-ink" aria-label="CulinaryState">
      <Glyph size={Math.round(size * 1.25)} />
      <span className="serif" style={{ fontSize: size * 0.86, fontWeight: 500, letterSpacing: "-0.01em", lineHeight: 1 }}>
        CulinaryState
      </span>
    </span>
  );
}

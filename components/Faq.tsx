export type QA = { q: string; a: React.ReactNode };

export function Faq({ items }: { items: QA[] }) {
  return (
    <div className="divide-y divide-line rounded-2xl border border-line bg-white">
      {items.map((it) => (
        <details key={it.q} className="group px-5 py-4">
          <summary className="flex cursor-pointer items-start justify-between gap-4 font-semibold text-ink">
            {it.q}
            <span aria-hidden className="chev mt-0.5 text-xl leading-none text-navy transition">+</span>
          </summary>
          <div className="mt-3 space-y-3 text-[15px] leading-relaxed text-muted">{it.a}</div>
        </details>
      ))}
    </div>
  );
}

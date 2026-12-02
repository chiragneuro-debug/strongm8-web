export function Logo({ className = "" }: { className?: string }) {
  return (
    <span className={`inline-flex items-center gap-2 ${className}`}>
      <span aria-hidden className="flex h-8 w-8 items-center justify-center rounded-lg bg-navy text-[15px] font-extrabold tracking-tight text-white">
        M<span className="text-amber">8</span>
      </span>
      <span className="text-lg font-extrabold tracking-tight text-ink">
        Strong<span className="text-navy">M8</span>
      </span>
    </span>
  );
}

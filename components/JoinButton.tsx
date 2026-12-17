import { JOIN_URL } from "@/lib/site";

export function JoinButton({ className = "", size = "lg" }: { className?: string; size?: "lg" | "sm" }) {
  const pad = size === "lg" ? "px-6 py-3.5 text-base" : "px-4 py-2 text-sm";
  return (
    <a
      href={JOIN_URL}
      className={`inline-flex items-center justify-center rounded-xl bg-amber font-bold text-ink shadow-sm transition hover:brightness-95 focus:outline-none focus-visible:ring-4 focus-visible:ring-amber/40 ${pad} ${className}`}
    >
      Join the waitlist
    </a>
  );
}

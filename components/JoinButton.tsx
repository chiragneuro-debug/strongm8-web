import { JOIN_URL, SLOTS_OPEN } from "@/lib/site";

export function JoinButton({ className = "", size = "lg" }: { className?: string; size?: "lg" | "sm" }) {
  const pad = size === "lg" ? "px-6 py-3.5 text-base" : "px-4 py-2 text-sm";
  return (
    <a
      href={JOIN_URL}
      className={`inline-flex items-center justify-center rounded-xl bg-amber font-semibold text-white shadow-sm transition hover:bg-amber-dark focus:outline-none focus-visible:ring-4 focus-visible:ring-amber/40 ${pad} ${className}`}
    >
      {SLOTS_OPEN ? "Apply to train with me" : "Join the waitlist"}
    </a>
  );
}

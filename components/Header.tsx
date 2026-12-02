import Link from "next/link";
import { Logo } from "./Logo";
import { JoinButton } from "./JoinButton";
import { NAV } from "@/lib/site";

export function Header() {
  return (
    <header className="sticky top-0 z-20 border-b border-line/70 bg-white/90 backdrop-blur">
      <div className="mx-auto flex max-w-5xl items-center justify-between gap-4 px-5 py-3">
        <Link href="/" aria-label="StrongM8 home"><Logo /></Link>
        <nav className="hidden items-center gap-6 text-sm font-medium text-muted sm:flex">
          {NAV.slice(1).map((n) => (
            <Link key={n.href} href={n.href} className="hover:text-navy">{n.label}</Link>
          ))}
          <JoinButton size="sm" />
        </nav>
        <div className="flex items-center gap-3 sm:hidden">
          <Link href="/about/" className="text-sm font-medium text-muted">How it works</Link>
          <JoinButton size="sm" className="!px-3" />
        </div>
      </div>
    </header>
  );
}

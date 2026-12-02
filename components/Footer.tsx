import Link from "next/link";
import { APP_URL, COMPANY, EMAIL, LEGAL } from "@/lib/site";

export function Footer() {
  return (
    <footer className="mt-20 border-t border-line bg-paper">
      <div className="mx-auto grid max-w-5xl gap-8 px-5 py-10 text-sm text-muted sm:grid-cols-3">
        <div>
          <p className="font-semibold text-ink">StrongM8</p>
          <p className="mt-1">Online strength &amp; conditioning coaching by Dr. Chirag Jain.</p>
        </div>
        <ul className="space-y-2">
          <li><Link href="/about/" className="hover:text-navy">How it works</Link></li>
          <li><Link href="/contact/" className="hover:text-navy">Contact</Link></li>
          <li><a href={APP_URL} className="hover:text-navy">Client sign-in</a></li>
          <li><a href={`mailto:${EMAIL}`} className="hover:text-navy">{EMAIL}</a></li>
        </ul>
        <ul className="space-y-2">
          {LEGAL.map((l) => (
            <li key={l.href}><Link href={l.href} className="hover:text-navy">{l.label}</Link></li>
          ))}
        </ul>
      </div>
      <p className="border-t border-line px-5 py-4 text-center text-xs text-muted">
        © {new Date().getFullYear()} StrongM8 · {COMPANY}. All rights reserved.
      </p>
    </footer>
  );
}

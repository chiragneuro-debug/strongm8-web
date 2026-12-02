import fs from "node:fs";
import path from "node:path";

// The legal text is copied word for word from the old WordPress pages
// (content/*.html). The app's terms screen links here and records
// TERMS_VERSION, so any wording change means updating strongm8-app/lib/terms.ts.
export function LegalPage({ title, file }: { title: string; file: string }) {
  const html = fs.readFileSync(path.join(process.cwd(), "content", file), "utf8");
  return (
    <article className="mx-auto max-w-3xl px-5 pt-12 sm:pt-16">
      <h1 className="text-3xl font-extrabold tracking-tight sm:text-4xl">{title}</h1>
      <div className="legal mt-8 text-[15px] text-ink/90" dangerouslySetInnerHTML={{ __html: html }} />
    </article>
  );
}

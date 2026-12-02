import Link from "next/link";

export default function NotFound() {
  return (
    <section className="mx-auto max-w-3xl px-5 py-24 text-center">
      <h1 className="text-3xl font-extrabold">Page not found</h1>
      <p className="mt-3 text-muted">That page doesn&apos;t exist (any more).</p>
      <Link href="/" className="mt-6 inline-block font-semibold text-navy hover:underline">Go to the homepage →</Link>
    </section>
  );
}

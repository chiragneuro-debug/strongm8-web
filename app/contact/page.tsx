import type { Metadata } from "next";
import { ADDRESS, APP_URL, COMPANY, EMAIL, SLOTS_OPEN } from "@/lib/site";
import { JoinButton } from "@/components/JoinButton";

export const metadata: Metadata = {
  title: "Contact",
  description: "Contact StrongM8: email, company and address details.",
  alternates: { canonical: "/contact/" },
  openGraph: { url: "/contact/", title: "Contact – StrongM8" },
};

export default function Contact() {
  return (
    <section className="mx-auto max-w-3xl px-5 pt-12 sm:pt-16">
      <h1 className="text-4xl font-extrabold tracking-tight">Contact</h1>
      <div className="mt-8 grid gap-4 sm:grid-cols-2">
        <div className="rounded-2xl border border-line p-5">
          <h2 className="font-bold">Want to train with me?</h2>
          <p className="mt-2 text-muted">{SLOTS_OPEN ? "Coaching slots are open now. Join the waitlist and I'll message you on WhatsApp to get started." : "Join the waitlist and I'll message you on WhatsApp when a spot opens."}</p>
          <JoinButton size="sm" className="mt-4" />
        </div>
        <div className="rounded-2xl border border-line p-5">
          <h2 className="font-bold">Already a client?</h2>
          <p className="mt-2 text-muted">Message me in the chat in the StrongM8 app.</p>
          <a href={APP_URL} className="mt-4 inline-block font-semibold text-navy hover:underline">Open the app →</a>
        </div>
      </div>
      <dl className="mt-8 space-y-4 rounded-2xl bg-paper p-5">
        <div>
          <dt className="text-sm font-semibold text-muted">Email</dt>
          <dd><a href={`mailto:${EMAIL}`} className="font-semibold text-navy hover:underline">{EMAIL}</a></dd>
        </div>
        <div>
          <dt className="text-sm font-semibold text-muted">Company</dt>
          <dd>StrongM8 is a product of {COMPANY}.</dd>
        </div>
        <div>
          <dt className="text-sm font-semibold text-muted">Address</dt>
          <dd>{ADDRESS}</dd>
        </div>
      </dl>
    </section>
  );
}

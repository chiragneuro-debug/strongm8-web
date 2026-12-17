import Link from "next/link";
import { JoinButton } from "@/components/JoinButton";
import { Pricing } from "@/components/Pricing";
import { Faq } from "@/components/Faq";
import { SLOTS_OPEN, SITE_URL, EMAIL } from "@/lib/site";
import { homeFaq } from "@/lib/faq";

const goals = [
  "Lose weight or body fat",
  "Put on muscle or lean mass",
  "Be healthier overall",
  "Be more athletic",
  "Improve your mobility, endurance or speed",
  "Improve your bone density and strength",
  "Prevent or improve diabetes, high blood pressure or cholesterol problems",
];

const features = [
  { t: "A plan built on your tests", d: "We start with your fitness tests and training history, then add blood tests and body composition by Week 4, so your plan fits your health, not a template." },
  { t: "Your program in the StrongM8 app", d: "Each week's sessions are in the app, with how to do every exercise. Log your sets as you go." },
  { t: "Technique checked on video", d: "Record your last set and upload it in the app. I review your form until I'm confident in your technique." },
  { t: "A weekly check-in call", d: "A short video call every week on your progress, technique, weight and nutrition, and next week's plan." },
  { t: "Nutrition guidance", d: "Macro targets from your body composition, and practical advice to eat for your health and your goals." },
  { t: "Message me any time", d: "Questions between calls go straight to me in the app's chat." },
];

const steps = [
  { t: "Join the waitlist", d: SLOTS_OPEN ? "Tell me your goals. Slots are open, so I'll message you soon to get started." : "Tell me your goals. I'll message you when a spot opens." },
  { t: "About you", d: "In the app, pay the onboarding fee and tell me your goals, schedule, training history and health. I confirm your level." },
  { t: "Tests and Start call", d: "Do a few simple fitness tests (about 45 minutes), then we go through your results on a Start call within a week." },
  { t: "Train", d: "Subscribe weekly and start your plan, with video technique checks and a weekly check-in." },
];

const jsonLd = {
  "@context": "https://schema.org",
  "@type": "ProfessionalService",
  name: "StrongM8",
  url: SITE_URL,
  email: EMAIL,
  description: "One-to-one online strength and conditioning coaching by a medical doctor and certified strength & conditioning coach.",
  areaServed: "Worldwide",
  founder: { "@type": "Person", name: "Chirag Jain", jobTitle: "Medical doctor and certified strength & conditioning coach" },
  address: { "@type": "PostalAddress", streetAddress: "101 Oxford Towers, 139 HAL Old Airport Road, Hulsur", addressLocality: "Bangalore", addressRegion: "Karnataka", postalCode: "560008", addressCountry: "IN" },
};

export default function Home() {
  return (
    <>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }} />

      {/* Hero */}
      <section className="bg-gradient-to-b from-navy-tint to-white">
        <div className="mx-auto max-w-5xl px-5 pb-14 pt-12 sm:pb-20 sm:pt-20">
          <p className="text-sm font-semibold uppercase tracking-wide text-navy">One-to-one online coaching · India &amp; worldwide</p>
          <h1 className="mt-3 max-w-3xl text-4xl font-extrabold leading-[1.1] tracking-tight text-ink sm:text-6xl">
            Get stronger and healthier, coached by a <span className="text-navy">doctor</span>.
          </h1>
          <p className="mt-5 max-w-2xl text-lg leading-relaxed text-muted">
            I&apos;m Chirag, a medical doctor and certified Strength &amp; Conditioning Coach. I build your training around your
            health tests, check your technique on video, and review your progress with you every week.
          </p>
          <div className="mt-8 flex flex-col gap-3 sm:flex-row sm:items-center">
            <JoinButton />
            <Link href="#how" className="inline-flex items-center justify-center rounded-xl px-6 py-3.5 font-semibold text-navy hover:bg-navy-tint">
              See how it works ↓
            </Link>
          </div>
          <p className="mt-4 flex items-center gap-2 text-sm text-muted">
            <span aria-hidden className={`h-2 w-2 shrink-0 rounded-full ${SLOTS_OPEN ? "bg-green-600" : "bg-amber"}`} />
            {SLOTS_OPEN
              ? "Coaching slots are open now. Sign up through the waitlist and I'll message you to get started."
              : "All spots are full right now. Join the waitlist and I'll message you when one opens."}
          </p>
        </div>
      </section>

      {/* Who it's for */}
      <section className="mx-auto max-w-5xl px-5 py-14">
        <h2 className="text-2xl font-extrabold tracking-tight sm:text-3xl">Is this for you?</h2>
        <p className="mt-2 text-muted">Coaching with me is a good fit if you want to:</p>
        <ul className="mt-6 grid gap-3 sm:grid-cols-2">
          {goals.map((g) => (
            <li key={g} className="flex items-start gap-3 rounded-xl border border-line bg-white px-4 py-3">
              <span aria-hidden className="mt-0.5 text-amber">✓</span>
              <span>{g}</span>
            </li>
          ))}
        </ul>
      </section>

      {/* What you get */}
      <section className="bg-paper">
        <div className="mx-auto max-w-5xl px-5 py-14">
          <h2 className="text-2xl font-extrabold tracking-tight sm:text-3xl">What you get</h2>
          <p className="mt-2 max-w-2xl text-muted">Evidence-based training, nutrition guidance and real accountability, all in one app.</p>
          <div className="mt-8 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            {features.map((f) => (
              <div key={f.t} className="rounded-2xl border border-line bg-white p-5">
                <h3 className="font-bold text-ink">{f.t}</h3>
                <p className="mt-2 text-[15px] leading-relaxed text-muted">{f.d}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* How it works */}
      <section id="how" className="mx-auto max-w-5xl scroll-mt-20 px-5 py-14">
        <h2 className="text-2xl font-extrabold tracking-tight sm:text-3xl">How it works</h2>
        <ol className="mt-8 grid gap-4 sm:grid-cols-4">
          {steps.map((s, i) => (
            <li key={s.t} className="rounded-2xl border border-line bg-white p-5">
              <span className="flex h-8 w-8 items-center justify-center rounded-full bg-navy text-sm font-bold text-white">{i + 1}</span>
              <h3 className="mt-3 font-bold">{s.t}</h3>
              <p className="mt-1 text-[15px] leading-relaxed text-muted">{s.d}</p>
            </li>
          ))}
        </ol>
        <Link href="/about/" className="mt-6 inline-block font-semibold text-navy hover:underline">Read the full step-by-step guide →</Link>
      </section>

      {/* Pricing */}
      <section id="pricing" className="bg-paper">
        <div className="mx-auto max-w-5xl scroll-mt-20 px-5 py-14">
          <h2 className="text-2xl font-extrabold tracking-tight sm:text-3xl">Pricing</h2>
          <p className="mt-2 text-muted">Simple and weekly. No long contracts.</p>
          <div className="mt-8"><Pricing /></div>
        </div>
      </section>

      {/* FAQ */}
      <section className="mx-auto max-w-3xl px-5 py-14">
        <h2 className="text-2xl font-extrabold tracking-tight sm:text-3xl">Questions</h2>
        <div className="mt-6"><Faq items={homeFaq} /></div>
      </section>

      {/* Final CTA */}
      <section className="mx-auto max-w-5xl px-5">
        <div className="rounded-3xl bg-navy px-6 py-12 text-center text-white sm:px-12">
          <h2 className="text-3xl font-extrabold tracking-tight">Tomorrow will never come. Start today.</h2>
          <p className="mx-auto mt-3 max-w-xl text-navy-tint">
            {SLOTS_OPEN ? "Coaching slots are open now. Sign up through the waitlist." : "Spots are full right now, and the waitlist is first come, first served."}
          </p>
          <JoinButton className="mt-7" />
        </div>
      </section>
    </>
  );
}

import type { Metadata } from "next";
import { SLOTS_OPEN } from "@/lib/site";
import { JoinButton } from "@/components/JoinButton";
import { Pricing } from "@/components/Pricing";
import { Faq } from "@/components/Faq";
import { homeFaq } from "@/lib/faq";

export const metadata: Metadata = {
  title: "How it works",
  description: "Step by step: how online strength and conditioning coaching with Dr. Chirag Jain works, from the waitlist to your weekly check-ins.",
  alternates: { canonical: "/about/" },
  openGraph: { url: "/about/", title: "How it works – StrongM8" },
};

const steps: { t: string; body: React.ReactNode }[] = [
  {
    t: "Join the waitlist",
    body: <p>Spots are limited so I can give every client proper attention. {SLOTS_OPEN ? "Coaching slots are open now: join the waitlist with your goals and I'll message you on WhatsApp to get started." : "Join the waitlist with your goals and I'll message you on WhatsApp when a spot opens."} You then sign in to the StrongM8 app with the email you gave.</p>,
  },
  {
    t: "About you",
    body: (
      <>
        <p>In the app you pay the onboarding fee and fill in About you: your goals, the days and times you can train, where you train and what equipment you have, your training history and a few health questions. It takes about 10 minutes.</p>
        <p>From your answers the app suggests a level. I check it and confirm it, and if any of your health answers need a closer look, I go through them with you first.</p>
      </>
    ),
  },
  {
    t: "Fitness tests",
    body: <p>Once your level is confirmed, your fitness tests open in the app: simple tests of strength, endurance, flexibility, balance and aerobic fitness, chosen for your level. They take about 45 minutes, mostly on your own. You also share your recent workouts and keep a 3-day food log.</p>,
  },
  {
    t: "Start call",
    body: <p>Within a week of your tests opening, we have a Start call of about 40 minutes. We go through your results and your goals and set up your first week of training. You book it in the app.</p>,
  },
  {
    t: "Subscribe",
    body: <p>When your plan is ready, the app lets you know. You subscribe weekly in the app and Week 1 opens, usually about a week after you paid the onboarding fee. I also usually ask clients to take progress photos at the start. This is completely optional.</p>,
  },
  {
    t: "Train",
    body: (
      <>
        <p>Your weekly plan is in the StrongM8 app, with guidance on how to do every exercise. It usually includes mobility, resistance and cardiovascular training, plus anything else your goals need. You log your sessions, weight and nutrition in the app.</p>
        <p>You also record the last set of each resistance exercise and upload it in the app so I can check your technique. This isn&apos;t optional until I&apos;m confident in your technique.</p>
        <p>In your first two weeks you test how many reps you can do on the main lifts, so I can set your weights. By Week 4, please send recent blood test reports (less than 6 months old) and a body composition scan, ideally DEXA. If I need them before you start, I&apos;ll tell you.</p>
      </>
    ),
  },
  {
    t: "Weekly check-ins",
    body: <p>Every week we have a short video call about your progress, technique, weight, nutrition and the plan for the next week. You book it in the app, and you can message me in the app&apos;s chat between calls.</p>,
  },
];

export default function About() {
  return (
    <>
      <section className="bg-gradient-to-b from-navy-tint to-white">
        <div className="mx-auto max-w-3xl px-5 pb-10 pt-12 sm:pt-16">
          <p className="text-sm font-semibold uppercase tracking-wide text-navy">How it works</p>
          <h1 className="mt-2 text-4xl font-extrabold tracking-tight sm:text-5xl">Training with me, step by step</h1>
          <p className="mt-4 text-lg text-muted">From joining the waitlist to your first week of training, everything happens in the StrongM8 app.</p>
        </div>
      </section>

      <section className="mx-auto max-w-3xl px-5">
        <ol className="relative space-y-6 border-l-2 border-navy-tint pl-8">
          {steps.map((s, i) => (
            <li key={s.t} className="relative">
              <span className="absolute -left-[49px] flex h-8 w-8 items-center justify-center rounded-full bg-navy text-sm font-bold text-white ring-4 ring-white">{i + 1}</span>
              <h2 className="text-xl font-bold">{s.t}</h2>
              <div className="mt-2 space-y-3 leading-relaxed text-muted">{s.body}</div>
            </li>
          ))}
        </ol>
        <JoinButton className="mt-10" />
      </section>

      <section id="pricing" className="mx-auto mt-16 max-w-3xl scroll-mt-20 px-5">
        <h2 className="text-2xl font-extrabold tracking-tight">Pricing</h2>
        <div className="mt-6"><Pricing /></div>
      </section>

      <section className="mx-auto mt-16 max-w-3xl px-5">
        <h2 className="text-2xl font-extrabold tracking-tight">Frequently asked questions</h2>
        <div className="mt-6"><Faq items={homeFaq} /></div>
      </section>
    </>
  );
}

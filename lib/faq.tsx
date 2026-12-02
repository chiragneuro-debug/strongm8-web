import type { QA } from "@/components/Faq";
import { PRICES } from "@/lib/site";

export const homeFaq: QA[] = [
  {
    q: "How much does it cost?",
    a: <p>From {PRICES.from}: a one-time {PRICES.onboarding} onboarding fee (registration, onboarding and assessment), then {PRICES.weekly} a week. Outside India it&apos;s {PRICES.weeklyAbroad} a week, and the onboarding fee converts at the day&apos;s rate. Until {PRICES.until} it&apos;s {PRICES.onboardingNow} onboarding and {PRICES.weeklyNow} a week. Prices may change.</p>,
  },
  {
    q: "Are there any discounts?",
    a: <p>No. I think the plan is honestly quite reasonably priced, so please don&apos;t ask for discounts.</p>,
  },
  {
    q: "Will you give me a diet plan?",
    a: (
      <>
        <p>You&apos;ll track your diet and we&apos;ll look at your macronutrient and micronutrient intake together. I use your body composition to set your macro targets, share guidance on improving your diet for your health and your goals, and adjust your targets as we go.</p>
        <p>I don&apos;t write meal plans (telling you exactly what to eat every day). If you need one, please see a nutritionist.</p>
      </>
    ),
  },
  {
    q: "What tests will I need?",
    a: (
      <>
        <p>Recent blood test reports (less than 6 months old). Most of these are routine health-check tests; if you already have them, you won&apos;t need to repeat them.</p>
        <p>A body composition analysis, ideally a DEXA scan. If that isn&apos;t available to you, an impedance scale or skinfold calipers work too. You&apos;ll also do a few simple tests of strength, endurance, flexibility, balance and aerobic fitness.</p>
      </>
    ),
  },
  {
    q: "Can I cancel?",
    a: <p>Yes. You can cancel the weekly subscription any time and won&apos;t be charged again. Weeks already paid for aren&apos;t refunded. See the <a className="text-navy underline" href="/refund_returns/">Refund and Returns Policy</a>.</p>,
  },
];

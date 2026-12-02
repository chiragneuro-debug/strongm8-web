import { PRICES } from "@/lib/site";
import { JoinButton } from "./JoinButton";

export function Pricing() {
  return (
    <div className="rounded-2xl border border-line bg-white p-6 shadow-sm sm:p-8">
      <div className="grid gap-6 sm:grid-cols-2">
        <div>
          <p className="text-sm font-semibold uppercase tracking-wide text-muted">Onboarding (once)</p>
          <p className="mt-1 text-4xl font-extrabold text-ink">{PRICES.onboarding}</p>
          <p className="mt-2 text-sm text-muted">Registration, onboarding call, health &amp; fitness assessment and assessment call.</p>
        </div>
        <div>
          <p className="text-sm font-semibold uppercase tracking-wide text-muted">Coaching</p>
          <p className="mt-1 text-4xl font-extrabold text-ink">{PRICES.weekly}<span className="text-lg font-semibold text-muted"> / week</span></p>
          <p className="mt-2 text-sm text-muted">Outside India: {PRICES.weeklyAbroad} a week. Cancel any time.</p>
        </div>
      </div>
      <p className="mt-6 rounded-lg bg-paper px-4 py-3 text-sm text-muted">
        Prices from {PRICES.from}. Until {PRICES.until}: {PRICES.onboardingNow} onboarding and {PRICES.weeklyNow} a week.
        Payments are made securely in the StrongM8 app through Razorpay.
      </p>
      <JoinButton className="mt-6 w-full sm:w-auto" />
    </div>
  );
}

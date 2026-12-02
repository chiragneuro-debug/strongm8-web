import type { Metadata } from "next";
import { LegalPage } from "@/components/LegalPage";

export const metadata: Metadata = {
  title: "Refund and Returns Policy",
  description: "StrongM8 Refund and Returns Policy.",
  alternates: { canonical: "/refund_returns/" },
};

export default function Page() {
  return <LegalPage title="Refund and Returns Policy" file="refunds.html" />;
}

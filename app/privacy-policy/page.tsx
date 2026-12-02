import type { Metadata } from "next";
import { LegalPage } from "@/components/LegalPage";

export const metadata: Metadata = {
  title: "Privacy Policy",
  description: "StrongM8 Privacy Policy.",
  alternates: { canonical: "/privacy-policy/" },
};

export default function Page() {
  return <LegalPage title="Privacy Policy" file="privacy.html" />;
}

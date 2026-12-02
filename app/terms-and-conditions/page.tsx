import type { Metadata } from "next";
import { LegalPage } from "@/components/LegalPage";

export const metadata: Metadata = {
  title: "Terms of Use",
  description: "StrongM8 Terms of Use.",
  alternates: { canonical: "/terms-and-conditions/" },
};

export default function Page() {
  return <LegalPage title="Terms and Conditions" file="terms.html" />;
}

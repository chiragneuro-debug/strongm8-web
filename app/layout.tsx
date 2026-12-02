import type { Metadata, Viewport } from "next";
import "./globals.css";
import { Header } from "@/components/Header";
import { Footer } from "@/components/Footer";
import { SITE_URL } from "@/lib/site";

const description =
  "One-to-one online strength and conditioning coaching from a medical doctor and certified S&C coach. A plan built around your health tests, technique checked on video, and a weekly call.";

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  title: { default: "StrongM8 – Online strength coaching with a doctor", template: "%s – StrongM8" },
  description,
  alternates: { canonical: "/" },
  openGraph: { type: "website", siteName: "StrongM8", locale: "en_IN", url: "/", title: "StrongM8 – Online strength coaching with a doctor", description },
  twitter: { card: "summary_large_image" },
};

export const viewport: Viewport = { themeColor: "#2B4C7E", width: "device-width", initialScale: 1 };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="min-h-screen font-sans antialiased">
        <a href="#main" className="sr-only focus:not-sr-only focus:absolute focus:left-2 focus:top-2 focus:z-50 focus:rounded focus:bg-white focus:px-3 focus:py-2">Skip to content</a>
        <Header />
        <main id="main">{children}</main>
        <Footer />
      </body>
    </html>
  );
}

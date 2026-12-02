// Everything that changes now and then lives here: links, prices, contact.
export const SITE_URL = "https://strongm8.com";
export const JOIN_URL = "https://app.strongm8.com/join";
export const APP_URL = "https://app.strongm8.com";
export const EMAIL = "admin@strongm8.com";
export const COMPANY = "Neuroxis Enterprises (OPC) Private Limited";
export const ADDRESS = "101 Oxford Towers, 139 HAL Old Airport Road, Hulsur, Bangalore, Karnataka, India 560008";

// Slots: set OPEN to true when you're taking new clients straight away.
export const SLOTS_OPEN = false;

// Prices (must match the app's price tables).
export const PRICES = {
  from: "1 January 2027",
  onboarding: "₹4,000",
  weekly: "₹1,500",
  weeklyAbroad: "US$18 · £14 · €15 · CA$24 · HK$135",
  until: "31 December 2026",
  onboardingNow: "₹2,000",
  weeklyNow: "₹1,000",
};

export const NAV = [
  { href: "/", label: "Home" },
  { href: "/about/", label: "How it works" },
  { href: "/contact/", label: "Contact" },
];

export const LEGAL = [
  { href: "/terms-and-conditions/", label: "Terms of Use" },
  { href: "/privacy-policy/", label: "Privacy Policy" },
  { href: "/refund_returns/", label: "Refund and Returns Policy" },
];

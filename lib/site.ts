// Everything that changes now and then lives here: links, prices, contact.
export const SITE_URL = "https://strongm8.com";
export const JOIN_URL = "https://app.strongm8.com/join";
export const APP_URL = "https://app.strongm8.com";
export const EMAIL = "admin@strongm8.com";
export const COMPANY = "Neuroxis Enterprises (OPC) Private Limited";
export const ADDRESS = "101 Oxford Towers, 139 HAL Old Airport Road, Hulsur, Bangalore, Karnataka, India 560008";

// Slots: true = coaching slots open (sign up through the waitlist); false = full.
export const SLOTS_OPEN = true;

// Prices (must match the app's price tables).
export const PRICES = {
  onboarding: "₹4,000",
  weekly: "₹1,500",
  weeklyAbroad: "US$18 · £14 · €15 · CA$24 · HK$135",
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

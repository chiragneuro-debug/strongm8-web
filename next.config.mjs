// Old WordPress addresses that no longer exist send people somewhere useful
// (permanent redirects keep any Google ranking they had).
const JOIN = "https://app.strongm8.com/join";
const gone = [
  ["/shop", JOIN], ["/shop/:p*", JOIN], ["/cart", JOIN], ["/checkout", JOIN], ["/checkout/:p*", JOIN],
  ["/product/:p*", JOIN], ["/product-category/:p*", JOIN], ["/my-account", "https://app.strongm8.com"], ["/my-account/:p*", "https://app.strongm8.com"],
  ["/book-appointment", "/contact/"], ["/my-bookings", "/contact/"], ["/thank-you", "/"], ["/cancel-appointment", "/contact/"],
  ["/cancel-payment", "/contact/"], ["/appointment-cancellation-confirmation", "/contact/"],
  ["/strongm8-guide", "/about/"], ["/admin", "/"], ["/author/:p*", "/"], ["/category/:p*", "/"], ["/feed", "/"],
  ["/wp-admin", "/"], ["/wp-admin/:p*", "/"], ["/wp-login.php", "/"], ["/wp-sitemap.xml", "/sitemap.xml"],
];

/** @type {import('next').NextConfig} */
export default {
  trailingSlash: true,
  poweredByHeader: false,
  async redirects() {
    return gone.map(([source, destination]) => ({ source, destination, permanent: true }));
  },
  async headers() {
    return [{
      source: "/:path*",
      headers: [
        { key: "X-Content-Type-Options", value: "nosniff" },
        { key: "X-Frame-Options", value: "DENY" },
        { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
        { key: "Strict-Transport-Security", value: "max-age=63072000; includeSubDomains" },
        { key: "Permissions-Policy", value: "camera=(), microphone=(), geolocation=()" },
      ],
    }];
  },
};

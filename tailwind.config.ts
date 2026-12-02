import type { Config } from "tailwindcss";

// Same palette as the StrongM8 app (strongm8-app/tailwind.config.ts).
const config: Config = {
  content: ["./app/**/*.{ts,tsx}", "./components/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        navy: { DEFAULT: "#2B4C7E", light: "#8FA7C7", dark: "#1F3A63", tint: "#EAF0F7" },
        amber: { DEFAULT: "#E08A3C", dark: "#C9742A", tint: "#FCF1E6" },
        ink: "#1C2630",
        muted: "#6B7585",
        line: "#E3E7ED",
        paper: "#F6F7F9",
      },
      fontFamily: {
        sans: ["-apple-system", "BlinkMacSystemFont", "Segoe UI", "Roboto", "Helvetica Neue", "Arial", "sans-serif"],
      },
    },
  },
  plugins: [],
};
export default config;

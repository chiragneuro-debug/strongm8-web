import { ImageResponse } from "next/og";

export const alt = "StrongM8 – Online strength coaching with a doctor";
export const size = { width: 1200, height: 630 };
export const contentType = "image/png";

export default function OgImage() {
  return new ImageResponse(
    (
      <div style={{ width: "100%", height: "100%", display: "flex", flexDirection: "column", justifyContent: "space-between", background: "#2B4C7E", color: "white", padding: 72 }}>
        <div style={{ display: "flex", alignItems: "center", gap: 20, fontSize: 44, fontWeight: 800 }}>
          <div style={{ display: "flex", width: 84, height: 84, borderRadius: 18, background: "white", color: "#2B4C7E", alignItems: "center", justifyContent: "center" }}>
            M<span style={{ color: "#E08A3C" }}>8</span>
          </div>
          StrongM8
        </div>
        <div style={{ display: "flex", flexDirection: "column" }}>
          <div style={{ fontSize: 72, fontWeight: 800, lineHeight: 1.1 }}>Get stronger and healthier,</div>
          <div style={{ fontSize: 72, fontWeight: 800, lineHeight: 1.1, color: "#E08A3C" }}>coached by a doctor.</div>
          <div style={{ fontSize: 32, marginTop: 24, color: "#EAF0F7" }}>One-to-one online strength &amp; conditioning coaching</div>
        </div>
      </div>
    ),
    size
  );
}

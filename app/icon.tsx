import { ImageResponse } from "next/og";

export const size = { width: 64, height: 64 };
export const contentType = "image/png";

// Same placeholder mark as the app icon, until the new logo.
export default function Icon() {
  return new ImageResponse(
    (
      <div style={{ width: "100%", height: "100%", display: "flex", alignItems: "center", justifyContent: "center", background: "#2B4C7E", color: "white", fontSize: 27, fontWeight: 800, borderRadius: 12 }}>
        M<span style={{ color: "#E08A3C" }}>8</span>
      </div>
    ),
    size
  );
}

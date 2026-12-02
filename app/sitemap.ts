import type { MetadataRoute } from "next";
import { SITE_URL } from "@/lib/site";

export default function sitemap(): MetadataRoute.Sitemap {
  const pages: [string, number][] = [["/", 1], ["/about/", 0.9], ["/contact/", 0.5], ["/terms-and-conditions/", 0.2], ["/privacy-policy/", 0.2], ["/refund_returns/", 0.2]];
  return pages.map(([p, priority]) => ({ url: `${SITE_URL}${p}`, priority }));
}

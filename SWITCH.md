# Moving strongm8.com from WordPress (Cloudways) to the new site (Vercel)

Nothing here touches email (GoDaddy mail), the app (app.strongm8.com) or the
Razorpay key. Do **not** regenerate the Razorpay key.

## Before the switch (Chirag)

1. **Website order 2623 (25 Nov 2026, ₹2,000).** This is the only payment through the
   website shop since 9 October. Check you know whose it is and that their onboarding
   fee is recorded for them in the app.
2. **Stop new shop sales.** In wp-admin → Products, set "Online Training Subscription"
   to Draft, so nobody pays on the old site before the switch.
3. **Exports for your records:**
   - WooCommerce orders: wp-admin → WooCommerce → Orders → Export (or Analytics → Orders → Download).
   - MailPoet subscribers, if you use it: MailPoet → Subscribers → Export.
4. **Full backup:** Cloudways → your application → Backup and Restore → Take Backup Now.
   Also download a copy to your computer: Cloudways only keeps backups while the server exists.

## Switch day

5. **Vercel:** project `strongm8-web` → Settings → Domains → add `strongm8.com`, then add
   `www.strongm8.com` and set it to redirect to `strongm8.com`. Vercel shows the DNS records to use.
6. **GoDaddy DNS** for strongm8.com (Domain → DNS → Manage):
   - Change the **A** record for `@` from `168.144.19.189` to the value Vercel shows.
   - Change the **CNAME** for `www` to the value Vercel shows.
   - Leave everything else alone: MX and SMTP records (email), TXT records (SPF, Google
     verification, Brevo), and the `app` CNAME (the app).
7. Tell Claude. Claude then:
   - fills in today's date and publishes the approved policies (scripts/legal),
   - checks every page, redirect and policy on strongm8.com on a phone-sized screen,
   - updates `TERMS_VERSION` in the app so clients are asked to agree to the new terms.
8. **Razorpay** (Settings → Webhooks): if there is a webhook that points to strongm8.com
   (WooCommerce's), delete it. Keep the one that points to app.strongm8.com. Don't touch the API keys.

## A week or two later

9. If all is well, download the latest Cloudways backup, then cancel the Cloudways server.
10. Optional: in Google Search Console, submit `https://strongm8.com/sitemap.xml`.

## Going back, if needed

Point the GoDaddy A record back to `168.144.19.189` (and `www` back to `strongm8.com`).
The WordPress site keeps running until Cloudways is cancelled.

PNEUMA DOMAIN MOUAU — SOCIAL CONNECT PORTAL

WHAT'S INCLUDED
- index.html: the complete responsive social-media landing page.
- generate_qr.py: creates a high-resolution print-ready QR code after the page has a public URL.

SOCIAL DESTINATIONS CURRENTLY SET UP
YouTube   https://www.youtube.com/@pastorpower
Telegram  https://t.me/pneumadomainmouau
Facebook  https://www.facebook.com/pneumadomainministrymouau
TikTok    https://www.tiktok.com/@pneumadomainmin.mouau

PUBLISH THE PORTAL FOR FREE (NETLIFY DROP)
1. Open https://app.netlify.com/drop in a browser.
2. Drag the entire pneuma_domain_portal folder onto the page.
3. Netlify publishes the static page and gives you a public address ending in netlify.app. You can claim/manage the site with an account if you want to keep managing it.
4. Copy that exact HTTPS address.

GENERATE THE FINAL QR CODE
The QR code has to contain the final public address. Creating it before the portal is published would produce a code that leads nowhere, so it is not pre-filled with a made-up URL.

After deployment, install the QR dependency if needed:
    python -m pip install qrcode[pil]

Then run from this folder:
    python generate_qr.py https://YOUR-LIVE-SITE-URL

It creates pneuma-domain-qr.png. Test the code with a phone before sending it to print.

NOTE
The page is ready, but no public hosting account or domain was available in this chat to publish it. The social profile addresses are set using the handles supplied in the reference; verify each account destination after publishing.

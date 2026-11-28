#!/usr/bin/env python3
"""Generate a print-ready QR code for the deployed Pneuma Domain portal.

Usage:
    python generate_qr.py https://YOUR-LIVE-SITE-URL

The QR code is intentionally generated only after a public URL exists.
"""
import argparse
import re
from pathlib import Path
import qrcode
from qrcode.constants import ERROR_CORRECT_H


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a QR code for the live Pneuma Domain portal.")
    parser.add_argument("url", help="Public HTTPS URL where index.html has been deployed")
    parser.add_argument("--output", default="pneuma-domain-qr.png", help="Output PNG file name")
    args = parser.parse_args()

    url = args.url.strip()
    if not re.match(r"^https://[^\s]+$", url, re.IGNORECASE):
        parser.error("Please provide the portal's real public HTTPS URL, e.g. https://your-site.netlify.app")

    qr = qrcode.QRCode(
        version=None,
        error_correction=ERROR_CORRECT_H,
        box_size=16,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)
    image = qr.make_image(fill_color="#102eaa", back_color="white").convert("RGB")
    output = Path(args.output).expanduser().resolve()
    image.save(output, dpi=(600, 600), optimize=True)
    print(f"QR code saved to: {output}")
    print(f"Encoded destination: {url}")


if __name__ == "__main__":
    main()

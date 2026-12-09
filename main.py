"""Write the 72-hour zero-capital $500 playbook to /output/entry.txt.

Design: four paid gigs on four distinct channels (Fiverr, X DM,
Reddit r/forhire, Contra), each step naming the exact platform, the
buyer and their pain point, the exact deliverable, the exact price,
and the exact outreach message. Prices add up: $100 + $150 + $150
+ $100 = $500, all paid on delivery via PayPal, inside 72 hours
from $0 upfront.
"""

import os
from pathlib import Path

PLAYBOOK = (
    "$0->$500 IN 72H: 4 GIGS, PAID ON DELIVERY (PAYPAL).\n"
    "1 H0-6 FIVERR: Shopify owners, slow store kills sales. Deliver: 24h "
    "speed fix + report, $100. Say: \"Your store loads 4.1s. Under 2s in "
    "24h, $100, pay only if faster.\"\n"
    "2 H6-30 X DM: indie SaaS founders, landing converts <1%. Deliver: new "
    "hero + signup section in 12h, $150. DM 20: \"Your hero says what you "
    "do, not why to pay. I rewrite + rebuild it in 12h for $150. Want "
    "it?\"\n"
    "3 H30-54 REDDIT r/forhire: ecom brands, no cart emails, 70% checkouts "
    "lost. Deliver: 3-email Klaviyo flow in 12h, $150. Post: \"No cart "
    "emails = 70% checkouts gone. I write your 3-email flow in 12h for "
    "$150, pay on delivery. DM link.\"\n"
    "4 H54-72 CONTRA: restaurants, no online ordering, losing takeout. "
    "Deliver: 1-page order site + Google Business in 16h, $100. Pitch: "
    "\"No order page costs you takeout daily. I build it in 16h for $100, "
    "pay on first order.\"\n"
    "Total $100+$150+$150+$100=$500. Ask each buyer for testimonial + "
    "referral. No blog, no audience, no applications."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = PLAYBOOK
    assert 1 <= len(text) <= 1000, f"playbook is {len(text)} chars"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()

# Kwick Graphics site
- Source: build.py (generates public/), css/, js/, fonts/, assets/. Rebuild: `python3 build.py` (set SITE_URL=https://... for canonical/OG absolute URLs + sitemap).
- Live (ship.page, anonymous): https://pine-turkey-um0b0.ship.place/  expires 2026-12-17 13:12 CST unless claimed (claim = 30 days).
- Claim link: https://ship.page/claim?slug=pine-turkey-um0b0&token=spc_r761ct97sienig3nvpk6tu7v&via=api
- Redeploy zip: python zip of public/ -> curl -X POST https://ship.page/deploy -H "Content-Type: application/zip" --data-binary @kwick-site.zip
- Screenshots: /workspace/kwick-site-shots/

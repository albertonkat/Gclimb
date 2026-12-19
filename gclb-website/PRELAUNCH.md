# Going live checklist

Draft builds (the default) are hidden from search engines. To publish the real site:

1. Replace every placeholder the launch check lists:
   `GO_LIVE=1 python3 build.py` stops and prints each draft note and photo/video placeholder still on the site.
2. In Netlify, set the environment variable `GO_LIVE` = `1` (Functions not needed), so the build there is the public one.
   Then redeploy. This turns on search indexing, `sitemap.xml`, `robots.txt` and canonical links.
3. Netlify: turn on Forms, send a test message; set `ANTHROPIC_API_KEY` for the chat (optional, set a spending limit).
4. Connect gclimbandbrace.com in Netlify (Domain management). At the registrar add only the website records
   (A record for the bare domain, CNAME for www). Never change MX or nameserver records: that is the email.
5. Scan the PostOp Kit box QR code, click through every page on a phone, send yourself a referral form by fax.

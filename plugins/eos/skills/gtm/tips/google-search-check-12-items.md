# Google search check: 12 items for a live site

Use when a live site doesn't show up in Google, even for its own name, and you want crawlability, page metadata and site-wide issues fixed.

## Prompt

```text
Send out 3 subagents to check these 12 things, then fix them all in one pass:

Crawling
- Curl every main page with Googlebot's user agent. The title and body text should be there without JS
- If the HTML is just an empty root, switch to server-side rendering or prerendering
- Only use robots.txt and noindex to block pages like admin and login
- Pages that don't exist should actually return a 404, not a 200 with a "not found" message
- Link between pages with <a href>, not just onClick navigation

Every page
- Give every page its own title, meta description and canonical, and point each canonical at its own page, not the whole site at the homepage
- Run Lighthouse and get LCP under 2.5 seconds and CLS under 0.1
- Convert images to WebP and give them a width, height and alt text
- Skip FAQ schema. Google stopped showing FAQ rich results in May 2026

Site-wide
- In sitemap.xml, list only URLs you want indexed that return a 200, and add the sitemap's URL to robots.txt
- Crawl the whole site, fix broken links, and make every redirect a single hop
- Add internal links to pages that no other page links to

Then:
"Send one subagent per group to check without editing anything, and list the URLs with problems and the files behind them. Then fix everything yourself from their lists in one pass. Before changing anything, curl every main page and note its title and how its body text starts. Curl them again when you're done and show me the before and after. Skip anything that doesn't apply, and at the end tell me which ones I have to log in to Search Console to confirm."
```

## How to use

- Paste the whole block into chat in the site's project, including the quoted line at the end: it curls every main page before and after so the user sees what Googlebot gets.
- The user gets the fixes in one pass, before-and-after page snapshots, and a list of things to confirm in Search Console themselves.
- Verify the FAQ-schema claim and the Core Web Vitals thresholds against Google's current docs before acting on them; search rules change. The model name in the first line is the author's choice.

## Why it works

Most "can't find my site" cases come from pages that render empty without JavaScript, wrong canonicals, soft 404s or a bad sitemap. Checking with Googlebot's user agent and plain curl shows what the crawler actually sees.

---
Adapted from Copybook, "Google search check: 12 items for a live site" (https://copybook.page/t/google-search-check-for-a-live-site), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2116304148228722833). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes; made the prompt model-neutral and removed the post's sharing line.

# Pre-launch check: 20 things that slow a site

Use when a site is slow before or after launch and you want images, fonts, bundles, database queries and hosting checked, fixed and measured before and after.

## Prompt

```text
Before you ship a vibe-coded site, send out 4 subagents to check these 20 things that slow it down, then fix them all in one pass:

Images and fonts
- Convert every image to WebP or AVIF, sized to how big it actually shows on the page
- Serve big images from Supabase Storage through next/image at the right size. On the Pro plan, Supabase's own image transformations work too
- Lazy-load images and videos below the fold, and load the big image at the top of the page first
- Load fonts the way your framework does it (next/font in Next.js), and keep it to one or two fonts
- Remove third-party scripts you don't use, and run analytics and chat widgets after the page has loaded

Frontend code
- Run a bundle analyzer to find the biggest packages, and where a whole library gets imported, import only the parts you use, like single lodash functions
- Load heavy components the first screen doesn't need, like charts, editors and maps, with dynamic import when they're needed
- Fetch the homepage data on the server, so the page opens with content already in it
- Stream AI answers as they're generated
- Show skeletons while data is still loading

Database and APIs
- Index the columns you filter and sort by, including the ones your RLS policies use, like user_id
- In RLS policies, write auth.uid() as (select auth.uid()) so it runs once per query
- Find N+1 queries and turn them into a single query
- Paginate long lists
- Cache API responses that are the same for everyone, and never cache anything tied to a logged-in user
- Move heavy work like sending emails, processing images and building reports to background jobs

Servers and network
- Put your server functions in the same region as your database. New Vercel projects run functions in US East by default
- Turn pages whose content rarely changes into static pages or ISR
- When a page calls APIs one after another, run them in parallel or merge them into one
- In Chrome, emulate a low-end Android phone on slow 4G and click through the main flows

The default medium effort is enough. The database group has to read queries and decide which indexes to add, so raise that one to high.

Then:
"Send one subagent per group to check it without editing anything, and note which file each issue is in and which page it affects. Run the database subagent at high effort. Before changing anything, run a production build (next build && next start in Next.js) or use a preview link, then run Lighthouse three times in mobile mode on the homepage and the two or three slowest pages and note the median. Then fix everything yourself from their lists, measure again the same way, and give me the before-and-after numbers. Don't remove features to gain speed. Ask me before removing dependencies, changing the deploy region or changing the database."
```

## How to use

- Paste the whole block into chat in the site's project. It assumes Next.js, Supabase and Vercel; tell the agent to skip items that don't fit the actual stack.
- Keep the quoted line at the end: it measures Lighthouse three times on a production build before and after, and makes the agent ask before removing dependencies, changing the deploy region or touching the database.
- The user gets an issue list per group, the fixes, and before-and-after median Lighthouse numbers.

## Why it works

Measuring a production build several times and taking the median gives real numbers to compare instead of a dev-server guess. Per the original post, the database group needs more effort because choosing indexes takes reading the actual queries.

---
Adapted from Copybook, "Pre-launch check: 20 things that slow a site" (https://copybook.page/t/check-20-things-that-slow-a-vibe-coded-site-down), originally posted by @Voxyz_ai (https://x.com/Voxyz_ai/status/2110083153930920113). Licensed CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Changes: removed Copybook's routing text, condensed the background, added usage notes; made the prompt model-neutral and removed the post's sharing line.

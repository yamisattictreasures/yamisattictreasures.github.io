# Free Traffic Plan — Yami's Attic Treasures (Claude version)

Prepared 2026-12-15 by Claude (chief of staff) at Derek's direction. One of three plans (Claude, Codex, Gemini) for Derek to compare. Free tools only; no paid ads.

## 0. Read this first (three things that change the plan)

1. **GitHub Pages' own terms say it may not be used to run an online business.** Its usage-limits page says Pages "is not intended for or allowed to be used as a free web-hosting service to run your online business, e-commerce site, or any other website that is primarily directed at either facilitating commercial transactions." A storefront with PayPal buy buttons is exactly that. Today's `index.html` is a brochure that sends buyers to eBay, which is a grey area. Adding checkout on the same host is not. **Recommendation:** keep the same repo and workflow but host on **Cloudflare Pages (free plan)**, pointed at `yamisattic.com`. Confirm Cloudflare's current free-plan terms permit commercial sites before switching; I did not verify that. This is Derek's decision and happens before launch. Everything below works on either host.
2. **eBay buyers cannot be steered to the website.** eBay's Links policy bars links to other sites in listings and descriptions (only other eBay pages, product videos, freight services and legally required info are allowed), and bars store names that are web addresses. Its outside-eBay policy also bars using contact information obtained through an eBay transaction to offer a sale off eBay. Section 3 is a compliance table. The funnel runs the other direction: **people find the website and Pinterest first, and the website sends them to eBay for items listed there.** Items only on the website are sold there.
3. **Google Business Profile may not be available.** Google requires in-person contact with customers. I verified the virtual-office restriction on Google's page, but I could not load Google's full eligibility text, so treat the in-person requirement as unverified until Derek checks it. An online-only business run from home probably does not qualify. See §6.4 for what to do.

**Honest expectation.** A brand-new domain with eight hand-coded items starts at roughly zero traffic. Everything in this plan is a plan to compound. The numbers in §2 and §9 are my planning estimates, not measured benchmarks. Replace them with real analytics after 60 days.

## 1. What the site is today (audited 2026-12-15)

`index.html` is a 327 KB single page with eight items hard-coded in a JavaScript array. Checked with grep:

| Missing | Why it matters |
|---|---|
| Per-item pages / URLs | Google and Pinterest rank pages, not JS arrays. No item can rank, be pinned, or be linked to. |
| Structured data (JSON-LD) | No Product, Organization, or LocalBusiness markup. No Google free product listings. |
| `og:image`, Twitter card, canonical, favicon | Shared links show no picture. |
| `robots.txt`, `sitemap.xml`, `CNAME` | No crawl guidance, no domain. |
| Analytics, Search Console | No data on what works. |
| Email capture | No way to bring a visitor back. |
| Own checkout | Every button leaves for eBay today. |

Good assets already there: 922 ratings and 100% positive feedback since 2011 (real social proof), a Collector's Guide section (content seed), the Koa videos in `~/Yamis Attic/Videos`, the GotPrint cards, and `scout.html`.

## 2. Channels ranked by traffic per hour of effort

Scores are my judgment, 5 = best. "Visits/hr" is relative, not a forecast. Hours are Yamiry's weekly time unless marked "agent."

| Rank | Channel | One-time setup | Weekly time | First traffic | Visits per hour | Notes |
|---|---|---|---|---|---|---|
| 1 | **Technical SEO + structured data + per-item pages** (§5) | 10–14 h, all agent | ~0.5 h | 2–8 weeks | 5 | Enabler for ranks 2, 3 and 6. Nothing else compounds without it. |
| 2 | **Pinterest** (§6.1) | 2 h | 2–3 h | 2–6 weeks | 5 | Pins stay live for months. Vintage, antiques and home decor are native Pinterest topics. |
| 3 | **Google free listings: Search Console + Merchant Center + image search** (§6.2) | 3 h | 0.25 h | 3–10 weeks | 4 | Free product listings and Google Images. Antique shoppers search by object name. |
| 4 | **Short video from existing Koa clips** (§6.3) | 2 h | 1 h | days, high variance | 3 | The clips already exist. Repurposing is cheap. |
| 5 | **Local Treasure Coast** (§6.4) | 3 h | 1 h | 1–4 weeks | 3 | Small volume, high intent. Also produces the local backlinks that help rank 1. |
| 6 | **Collector content: maker's-mark and "how to identify" pages** (§6.5) | 2 h | 1 h | 2–6 months | 3 | Slow, durable long-tail search traffic. |
| 7 | **Instagram + Facebook** (§6.6) | 2 h | 1.5 h | days | 2 | Reach is mostly existing followers. Use mainly to repost the same content. |
| 8 | **Email list** (§6.7) | 1.5 h | 0.5 h | needs traffic first | 2 | Low volume at first, but it is the only audience Yamiry owns. |
| 9 | **Collector communities** (§6.8) | 1 h | 0.5 h | days | 2 | Helpful identification replies only. Self-promotion gets removed. |
| 10 | **Backlinks and free directories** (§6.9) | 2 h | 0.25 h | slow | 1–2 | Helps ranking. Does not produce visitors directly. |

**Do not do now:** TikTok-first strategy, a Substack or blog separate from the site, Etsy cross-listing (a separate marketplace, not traffic), anything paid or boosted.

## 3. eBay-to-website funnel: what is allowed

Verified against eBay's Links policy (fetched 2026-12-15). The outside-eBay and fee-avoidance policies I could not load directly, so those rows rely on search summaries of eBay's pages. Mark them "confirm in Seller Hub help" before relying on them.

| Action | Status | Why |
|---|---|---|
| Website links to the eBay store and item listings | **Allowed** | Off-eBay, and it benefits eBay. Already on the site. |
| Pins, posts and videos that link to eBay listings | **Allowed** | eBay's rules govern what is on eBay. |
| Social-media bios linking both the website and the eBay store | **Allowed** | Off-eBay. |
| Linking Facebook, Instagram or Pinterest from eBay's Seller Hub **Social page** | **Allowed** | eBay's own tool. It posts listings to your accounts. |
| URL, ".com", or website name in an eBay store name, title, subtitle, item location or images | **Not allowed** | Links policy. |
| Website link in an eBay listing or description | **Not allowed** | Links policy lists the only permitted links. |
| Telling an eBay buyer in an eBay message, Best Offer or review reply to "buy it on my site" | **Not allowed** | Outside-eBay policy. A Private Offer inside eBay Messages is the sanctioned alternative. |
| Adding eBay buyers to the email list or contacting them off eBay | **Not allowed** | Barred use of contact info obtained through an eBay transaction. Email list sign-ups must come from the website, not from eBay orders. |
| Selling the same item on both eBay and the website | **Operational risk** | If it sells twice, eBay cancellations count as defects. Rule: every item is either on eBay or on the site, or the other listing ends the moment one sells. |
| **Package inserts: the thank-you card and business card** | **Grey, Derek decides** | I found no eBay policy that explicitly allows or bars inserts. Sellers on eBay's forum say it is common, but that is anecdote. The cards now print `ebay.com/usr/yamisattictreasures` plus a phone number (`branding/build_card.py`), which is the safe version. **Recommendation:** keep eBay-bound inserts exactly as they are. If Derek wants the website on a card, make a *second* business-card version for in-person use only (shows, shops, local networking) and never put it in an eBay package. |

**What the funnel legitimately is:** the website and Pinterest discover people who have never heard of the shop. For items that are on eBay, the item page sends them to eBay, where they buy with eBay buyer protection. For items on the website only, they buy on the site. That serves both channels without breaking policy.

## 4. Who does what

| Who | Does | Does not |
|---|---|---|
| **Yamiry** | Photographs items. Approves every item page before it goes live. Posts or schedules pins and social posts (agents draft, she approves). Local in-person outreach. Answers identification questions in collector groups. Supplies true item facts (measurements, marks, flaws). | Does not write code, JSON, or SEO. |
| **Claude (chief of staff)** | Owns this plan. Builds the item-page generator, JSON-LD, sitemap, RSS, and per-item copy from Yamiry's facts. Keeps the weekly checklist. Reviews Gemini and Codex drafts for policy flags. Carries the chosen plan into the binder. | No signups, no publishing, no sending without a go-ahead for that specific action. |
| **Codex / Gemini (as Derek assigns)** | Draft Pin descriptions, captions, alt text, and local-outreach emails from Yamiry's facts. Run the SEO audit after launch. | Same limits. They do not post anywhere. |
| **Muse** | Phone, voice and Meta-side errands (Facebook/Instagram business setup, Google Voice number). | Not for site work. |
| **Derek** | Buys the domain. Picks the host (§0). Creates or approves accounts (Pinterest, Google, Merchant Center, email service). Decides the package-insert question. | |

Standing rule from `RULES.md`: nothing uploads, publishes, sends or signs up without Derek's go-ahead for that specific action. Agents draft; people press the button.

## 5. Build into the site (agent work, ~10–14 hours total)

Do this before launch. Each item has a "done when."

1. **Per-item pages.** Move items out of the JS array into `items.json`. A small generator script produces `/item/<slug>/index.html` for each. Each page has: one H1 matching a buyer's search ("Vintage Murano Scavo Glass Vase, Italy, 10.5 in"), 4–8 photos with descriptive alt text and size/dimensions, maker/era/condition honestly stated, price, a buy button, shipping and returns text, and a link to similar items. *Done when: every item has a stable, human-readable URL.*
2. **Never delete a sold item's page.** Mark it "Sold," show similar available items, and keep the URL live. Sold pages keep ranking and collect links, and "sold price" pages help collectors. Set `availability` to SoldOut in the markup.
3. **Product structured data (JSON-LD) on every item page.** Example for a one-of-one used item:
   ```json
   {"@context":"https://schema.org","@type":"Product",
    "name":"Vintage Murano Scavo Glass Vase, Italy, 10.5 in",
    "image":["https://yamisattic.com/img/murano-scavo-1.jpg"],
    "description":"…honest condition and measurements…",
    "sku":"YAT-0001",
    "itemCondition":"https://schema.org/UsedCondition",
    "offers":{"@type":"Offer","price":"165.00","priceCurrency":"USD",
      "availability":"https://schema.org/InStock",
      "url":"https://yamisattic.com/item/murano-scavo-vase/",
      "itemCondition":"https://schema.org/UsedCondition",
      "shippingDetails":{"@type":"OfferShippingDetails", "…":"…"},
      "hasMerchantReturnPolicy":{"@type":"MerchantReturnPolicy","…":"…"}}}
   ```
   *Done when: Google's Rich Results Test passes for a sample item page.*
4. **Site-wide markup:** `Organization` (name, URL, logo, `sameAs` list of the eBay store, Pinterest, Instagram) on the home page. Add `LocalBusiness` only if Google Business Profile is approved (§6.4). Add `BreadcrumbList` on item pages.
5. **Basics:** `CNAME` for the domain, HTTPS enforced, `robots.txt`, auto-generated `sitemap.xml`, canonical tags, a favicon, `og:image` and Twitter card on every page. *Done when: sharing an item URL in Messages shows its photo and title.*
6. **Speed and images.** Serve resized images (WebP, under ~200 KB each). The current single page is 327 KB of HTML alone. *Done when: mobile Lighthouse in Chrome reports 90+ on Performance.*
7. **Analytics (free):** Cloudflare Web Analytics (no cookies, no banner) plus Google Search Console. Tag outbound links with `?utm_source=yamisattic.com&utm_medium=website` where the destination allows it (not on eBay-bound links, which eBay may strip anyway). Use UTM tags on every social link to the site.
8. **Email capture:** an embedded sign-up form on the home page and a footer form on item pages ("Get new arrivals by email — about one email a week").
9. **RSS feed (`/new.xml`)** listing the latest items. Pinterest can auto-publish pins from an RSS feed for a claimed website. Confirm that feature is still available in Pinterest Business settings before relying on it.
10. **Collector's Guide as real pages.** Today it is four paragraphs. Make it separate pages (see §6.5). Write original text; do not copy from the NotebookLM reference PDFs.
11. **Trust pages:** About (Yamiry, Port St. Lucie, since 2011, 922 ratings), Shipping, Returns, Contact. Google Merchant Center needs a visible returns and shipping policy.

## 6. Channel playbooks

### 6.1 Pinterest (rank 2)
- **Setup (Derek approves the account):** Pinterest Business account, claim `yamisattic.com`, turn on Rich Pins (Pinterest reads Open Graph/schema product tags), connect the RSS feed.
- **Boards:** ~8, named for what buyers search: "Vintage Murano & Italian Glass," "Antique Pottery & Art Pottery," "Vintage Jewelry & Designer Accessories," "Mid-Century Home Decor," "Antique Silver & Metalware," "Maker's Marks & Collector Tips," plus one for new arrivals.
- **Per item (agent drafts, Yamiry approves):** 3 pins from the same item — hero shot, detail/maker's-mark close-up, styled-in-room shot — each with a keyword-rich title, 2–3 sentence description, and link to the item page.
- **Cadence:** 10–15 new pins a week. Pinterest favors fresh pins on a steady schedule. Schedule them with Pinterest's own free scheduler.
- **Reuse:** Re-pin the best item pins to relevant boards after 30 days.
- **eBay-listed items:** pin them with the website page as destination; that page links to eBay (allowed). Alternatively pin straight to the eBay listing.

### 6.2 Google (rank 3)
- **Search Console:** verify the domain with a DNS record, submit `sitemap.xml`, watch the Pages and Performance reports weekly for the first month.
- **Merchant Center free listings:** create an account (Derek approves), verify and claim the domain, add policies, upload a product feed from `items.json` (script generates the feed, agent work). Free listings let items appear in Google Shopping and Images at no cost. Requirements include shipping and returns info and, for used items, condition `used`. Merchant Center requires a business address; Derek should decide whether the LLC's registered address or a mailbox is acceptable (see §0 on the same issue with Google Business Profile).
- **Bing Webmaster Tools:** import the site from Search Console in one step. Submit the sitemap. Free and quick.
- **Image search:** descriptive filenames (`murano-scavo-vase-aqua-teal.jpg`), alt text, and a visible caption matter more than anything exotic.

### 6.3 Short video (rank 4)
- **Source:** the existing Koa and Derek clips in `~/Yamis Attic/Videos`, plus 15–30 second item clips (turn it, show the mark, show the scale).
- **Post to:** YouTube Shorts, Instagram Reels, Facebook Reels. Same file, three places. Add captions (CapCut or Instagram's built-in free captions).
- **Description:** link to the item page or eBay listing.
- **Use Koa as the recurring character** ("Koa found it") — Derek's idea and a differentiator. Avoid anything that implies endorsements or claims about the items that aren't true.

### 6.4 Local Treasure Coast (rank 5)
- **Google Business Profile — check eligibility first.** If Yamiry offers **local pickup by appointment** or sells at shows in person, a service-area profile (address hidden) may qualify. If the business is purely online, do not create a profile or a fake storefront address; suspended listings are hard to reverse. Virtual offices and mailboxes are not eligible addresses. Derek or Yamiry should read Google's current eligibility rules before applying. If ineligible, skip this item; the plan still works.
- **Apple Business Connect, Nextdoor Business Page, Facebook Page** (all free): same eligibility caution on Apple. Nextdoor's business pages are the lowest-risk local profile.
- **Local Facebook groups** for Port St. Lucie, Stuart and Fort Pierce buy/sell/trade and antiques groups: join as Yamiry, follow each group's rules, and post only where selling is allowed.
- **Local press and blogs:** one-time pitch to TCPalm, Macaroni KID Port St. Lucie, and local history blogs: "Port St. Lucie woman has run an antiques shop online since 2011." The Koa dog angle is a natural hook. Agents draft, Yamiry sends.
- **Chambers and directories:** St. Lucie, Martin County and Fort Pierce chambers. Membership fees apply, so the free step is listing in their public directories where available. Ask first.
- **Events:** my search found no confirmed upcoming Treasure Coast antique shows for 2027; sources found were marine flea markets, card shows and holiday craft markets. Booth fees are not free, so treat events as a later, paid-by-Yamiry decision, not part of this plan.
- **Sourcing tie-in:** the 40-store thrift list is a source of local relationships. Friendly shop owners can be "Find us online" referrals and may link to the site. This is optional.

### 6.5 Collector content (rank 6)
Highest long-term SEO value for an antiques shop. Write 2 per month, each 400–800 words with photos from items Yamiry has handled:
- "How to read a Murano glass label and signature"
- "Haviland Limoges backstamps by decade" (original summary, cite the source; don't paste reference PDFs)
- "Sterling vs silver-plate: five checks at a thrift counter"
- "What is Scavo glass?"
Each guide links to relevant in-stock items. Pinterest also loves a guide cover pin.

### 6.6 Instagram and Facebook (rank 7)
- 3 feed posts and 3–5 Stories a week, cut from the same photos and video as Pinterest. Link in bio: a simple "links" page on the site listing the eBay store, the new-arrivals page and the email sign-up.
- Post new arrivals as a weekly "Arrival Friday" set. Same hashtags each time, ~8–10 relevant ones (#vintageglass #antiquepottery #muranoglass etc.).
- Instagram and Facebook cannot be the main driver; they mostly reach people who already follow. Keep to the cadence and don't spend more than 1.5 h.
- Facebook Marketplace and local sale groups are a *sales* channel for bulky local-pickup items, not traffic. Mention only if Yamiry wants it.

### 6.7 Email list (rank 8)
- **Tool (free tier, confirm current limits at signup):** MailerLite, Brevo, or Buttondown. Pick one; Derek approves the account.
- **Lead magnet:** "Early access to new arrivals" and a one-page "Collector's Checklist: five marks to check before you buy."
- **Cadence:** one short email weekly or every two weeks: three new items, one tip, link to the site.
- **Compliance:** every email needs the sender's physical address and an unsubscribe link (CAN-SPAM). Sign-ups come from the website only, never from eBay buyers' data (§3).

### 6.8 Collector communities (rank 9)
- Reddit (r/Antiques, r/vintage, r/whatisthisthing, r/Glassware) and Facebook collector groups. Yamiry answers identification questions using real expertise. A profile link is fine; per-post links are not. Most subreddits remove self-promotion, so check each group's rules first.
- This builds reputation and links that do not look paid. It will not produce large traffic on its own.

### 6.9 Backlinks and free listings (rank 10)
- The eBay store has 14 years of history and 922 ratings, but links to the new domain must come from places other than eBay (§3).
- Easy free backlinks: Yamiry's own Facebook, Instagram, Pinterest, YouTube profiles; the LLC's state registration if it lists a website; Yelp (same eligibility caution as Google); local blogs from §6.4; collector clubs and forums that allow member links. Do not link the sourcing dashboard; it is an internal tool.

## 7. Cadence

**Per new item (~25 min incremental on top of listing):** photograph once → Yamiry sends facts → agent drafts item page, pins, caption → Yamiry approves → page publishes → 3 pins scheduled, 1 post, 1 Reel/Short.

| When | Task | Who | Time |
|---|---|---|---|
| Daily (5–10 min) | Reply to comments and messages. Check for sold items; mark pages sold. | Yamiry | 0.5 h/wk |
| Weekly | Approve drafted pins/posts for the week. Photograph and list new items. Post/schedule 10–15 pins, 3 IG posts, Stories, 1–2 short videos. | Yamiry | 4–5 h |
| Weekly | Draft the week's copy and check analytics; generate sitemap/feed. | Agents | n/a |
| Every two weeks | Send the email. | Yamiry approves; agent drafts | 0.5 h |
| Monthly | Publish 2 collector guides. Review Search Console and analytics; report top pages and top referrers. Retire what isn't working. | Agent drafts; Yamiry approves; Claude reports | 1.5 h |
| Quarterly | Re-pin top performers. Refresh stale item pages. Re-read §3 against eBay's current policy pages. | Claude + Yamiry | 2 h |

Total Yamiry time at steady state: **~6–7 h/week**. If it is less, cut in this order: Instagram/Facebook, collector communities, video; keep Pinterest, item pages and Search Console.

## 8. 30-day launch sequence

| Days | Step | Who | Needs Derek's approval |
|---|---|---|---|
| 1–3 | Decide hosting (§0). Buy `yamisattic.com`. Create the Pinterest Business, Search Console, Merchant Center accounts. | Derek | Yes (domain, accounts) |
| 3–10 | Build item-page generator, JSON-LD, sitemap, feed, analytics, email form, trust pages. | Claude / Codex | Review before push |
| 7–14 | Yamiry sends facts and photos for the first 15–20 items. Agents draft all pages and 45–60 pins. | Yamiry + agents | Yamiry approves copy |
| 14 | **Go live.** Submit sitemap to Google and Bing. Claim the domain on Pinterest. Verify Rich Pins. | Derek, Claude | Yes |
| 14–21 | Schedule the first month of pins. Post the launch on Facebook/Instagram. Join local groups. | Yamiry | |
| 21–30 | First two collector guides. Merchant Center feed approved. First email. First local-press pitch. | Agents draft; Yamiry sends | Yes, per send |
| 30 | Review: indexed pages, impressions, top sources. | Claude | |

## 9. What to measure (free)

Tools: Search Console (impressions, clicks, queries), Cloudflare Web Analytics (visits, referrers), Pinterest Analytics (impressions, outbound clicks), email provider stats, eBay Seller Hub traffic reports for the store itself.

Planning targets, **my guesses, not benchmarks**:

| Milestone | Indexed pages | Monthly site visits |
|---|---|---|
| Day 30 | most item pages indexed | tens |
| Day 90 | 40+ | low hundreds |
| Day 180 | 100+ | ~1,000 if Pinterest and search are compounding |

Decision rule at day 60: double the hours on whichever of Pinterest, Google, or video produced the most visits per hour; cut the lowest.

## 10. Open decisions for Derek

1. **Host:** GitHub Pages (violates its commercial-use terms once checkout goes live) or Cloudflare Pages free plan? Recommend the latter, confirm its terms first.
2. **Package inserts:** keep eBay-only (recommended), or approve a separate in-person card with the website?
3. **Google Business Profile:** is there any in-person element (pickup by appointment, shows)? If not, skip it.
4. **Business address** for Merchant Center and the email footer (CAN-SPAM requires a physical address): home, registered agent, or mailbox?
5. **Inventory rule:** each item on eBay or the site, never both at once (§3)?
6. **Email provider and Pinterest/Google accounts:** who creates them, and under which login?

## 11. Carry into the binder (once Derek picks a plan)

Section "Yami's Attic Treasures → Free traffic plan": the chosen channel ranking, the §3 eBay compliance table, the weekly checklist in §7, the §10 decisions with Derek's answers, and the day-60 review date. Replace the planning estimates in §2 and §9 with real analytics numbers at day 60.

## Sources (checked 2026-12-15)

- eBay Links policy: https://www.ebay.com/help/policies/listing-policies/links-policy?id=4248 (read directly)
- eBay offering to buy or sell outside eBay: https://www.ebay.com/help/policies/payment-policies/offering-buy-sell-outside-ebay-policy?id=4272 (page blocked my fetch; relied on search summaries, so confirm)
- eBay fee-avoidance policy: https://www.ebay.com/help/policies/selling-policies/selling-practices-policy/ebay-fee-avoidance-policy?id=4354 (summary only)
- eBay Seller Hub Social page guide: https://pages.ebay.com/stores-social-page-help
- GitHub Pages usage limits: https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits (read directly)
- Google Business Profile guidelines: https://support.google.com/business/answer/3038177 (virtual-office rule read directly; in-person requirement not confirmed)
- Google Merchant Center free listings: https://support.google.com/merchants/answer/13889434
- Pinterest product Rich Pins: https://developers.pinterest.com/docs/web-features/product-rich-pins/
- Treasure Coast events search: Macaroni KID Port St. Lucie guide https://portstlucie.macaronikid.com/guides/67aa1ea5abe3a63f48cf3ba5/2026-fairs-and-festivals-in-port-st-lucie-and-fort-pierce

**Not verified:** Cloudflare Pages commercial terms; current free-tier limits of MailerLite/Brevo/Buttondown; Pinterest RSS auto-publish availability; Google's in-person eligibility wording; eBay policy text on package inserts.

# Yami’s Attic Treasures | Free traffic plan
Codex proposal · 15 December 2026 · Port St. Lucie, Florida

**Start with three finds a week, one permanent collection and two places to share it.** Use local Facebook groups for early visitors and Pinterest for repeat discovery. Build search traffic around the marks, patterns and measurements collectors look up after individual pieces sell. Give every visitor a way to see available stock or request the next drop.

## Before sending traffic

- **Change the hosting plan.** [GitHub Pages terms](https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features#pages) prohibit using Pages to run an online business or ecommerce site. An external PayPal button doesn't resolve that. Keep GitHub for source control. Derek can publish a storefront-only folder to [Netlify Free](https://www.netlify.com/platform/) (commercial use allowed), monitor [free limits](https://www.netlify.com/pricing/) and keep paid upgrades off. Exclude Scout, sourcing notes and print files. Test on the included subdomain, then set the final HTTPS domain before promoting. Domain registration and payment processing are separate costs. This plan spends $0 on acquisition, subscriptions and printing.
- **One piece, one live checkout.** Yamiry assigns each SKU to eBay or direct in a private Google Sheet. An eBay item gets only a link to its exact listing. A direct item gets a quantity-one PayPal checkout only after testing that a second payment is blocked, including through a saved link. If that fails, confirm availability and reserve manually before sending a single invoice for an independent site inquiry. Never switch an eBay lead to direct. Before moving uncommitted stock, disable the old purchase route and verify it is closed. Honor existing bids, offers and orders.
- **Test one sale path on mobile.** Confirm price, shipping, returns, seller contact, back navigation and sold state. Omit the placeholder phone. Yamiry alerts the agent immediately on sale. Disable checkout at the provider, update the sheet, page, structured data and collection, then check the live URL. Reconcile daily and before every promotion.

## Priority by expected website visits per labor hour

Planning hypotheses for the first 30 days with no established audience. Minutes include human and agent work beyond normal listing creation. Setup is separate. Re-rank with actual sessions. A high reach post with no clicks earns zero.

| Rank | Channel | Weekly minutes | Why and what to do |
|---|---|---:|---|
| 1 | Local and collector Facebook groups | 20 | Existing audiences can click immediately. Yamiry checks rules, posts one useful photo story in each of two relevant groups and answers comments. Skip groups that ban business links for this test. |
| 2 | Pinterest organic | 20 | Reuse photos for three distinct linked Pins per week. Older Pins can keep sending collectors to an archive or collection. |
| 3 | Google Search and Images | 30 | Agent publishes three item pages and updates one collection. Slower indexing, strong reason to click on an exact pattern. Candidate for first place by day 90. |
| 4 | Facebook Page and Instagram | 10 | Reuse one short clip weekly. Page post links to the drop, Instagram Story uses a link sticker and profile points to New Arrivals. |
| 5 | Treasure Coast referrals | 10 | Yamiry approaches one relevant local partner a week. A single lasting guide link can outperform weekly posting. |
| 6 | Opt-in email | 5 average | Starts empty. Send every other week once subscribed readers exist. Move up as repeat clicks grow. |

Allow another 10 minutes weekly for reporting, **105 minutes total**. Budget a separate half-day for initial templates, hosting and measurement, then time any extra development separately. With only 60 minutes, keep product pages, Pinterest and reporting. Business Profile is conditional. Give eBay zero time as an outbound acquisition channel.

## One weekly batch

**Monday · Yamiry, 15 minutes.** Pick three pieces with clear marks or distinctive shapes. Supply existing photos, a base or clasp close-up, scale, dimensions, flaws, known maker, price, SKU, channel and live URL. Record a ten-second turn in window light for one. Separate observations from guesses. Approve facts and prices before release.

**Tuesday · agents, 45 minutes.** Generate pages from the sheet’s public fields, refresh New Arrivals, check links and prepare three vertical 2:3 graphics in Canva Free using original photos. Use Pinterest’s free business account and native scheduler for Tuesday, Thursday and Saturday. Start boards for Vintage Pottery & Glass, Vintage Jewelry and Florida Finds. Match each Pin to the narrowest useful page.

Example for a hypothetical blue vase, only if supported by the photos:

- Full view → item page. “Cobalt blue glass bud vase, 7 inches tall — see rim and base.”
- Base detail → illustrated guide. “What to photograph when identifying an unmarked glass vase.”
- Styled grouping → live glass collection. “Three small blue glass shapes for a sunny shelf.”

**Wednesday through Friday · Yamiry, 30 minutes.** Publish approved social posts, respond and make one partner contact. Use Meta Business Suite for the Page and Instagram. Post the clip with captions showing height, maker’s mark and wear. In groups disclose ownership and follow promotion days. Example: “I run Yami’s Attic Treasures in Port St. Lucie. The rim looks smooth straight on, but side light shows a tiny chip. Here are both angles and the measurements.” Add the item link only where allowed. No unsolicited DMs.

**Alternate Fridays · agent drafts, Yamiry sends, 10 minutes per send.** Add a free Brevo signup form to collections and sold pages. Offer “Three new finds every other Friday.” Use confirmed opt-in, keep consent records, include a valid business mailing address and unsubscribe link, and honor removals. If no suitable address is available, defer sends. Link three available finds and one identification tip. Recheck stock before sending. Stay within free limits.

**Sunday · agent, 10 minutes.** Report results to Derek and Yamiry and nominate one change for the next batch.

## Build pages that remain useful when stock changes

The current home page sends Featured Treasures and category shoppers toward eBay. Keep a clearly labeled eBay store link. Add an internal New Arrivals destination, turn Pottery & Glass and Jewelry & Watches into browsable collections as inventory allows, and give each featured card its own permanent page. Expand A Collector’s Guide with actual examples.

1. Serve readable HTML at stable URLs such as `/finds/blue-glass-bud-vase-yat042/`. Use a unique title and text H1 with verified maker, pattern, form and size. Write a short description with dimensions, damage, price, shipping and return terms. Link back to the collection and two related available items. Avoid unsupported dates and invented brand names.
2. Export original photos to crawlable WebP or JPEG URLs. Use descriptive filenames, width and height, literal alt text and a share image. Show scale, underside and defects. Use self-canonicals without tracking parameters, one preferred host, internal HTML links, robots.txt and sitemap.xml. Submit in Google Search Console and Bing Webmaster Tools. Inspect one item, collection and guide after deployment.
3. Add Organization JSON-LD on home with actual name, URL, logo and verified social profiles. Use BreadcrumbList on nested pages. For directly purchasable items render [Product and Offer JSON-LD](https://developers.google.com/search/docs/appearance/structured-data/merchant-listing) from the same record as visible content. Example only, replace all values before publishing:

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "Cobalt blue glass bud vase, 7 inches",
  "sku": "YAT042",
  "image": ["https://yamisattic.com/images/yat042-vase.webp"],
  "description": "Unmarked glass vase with a small rim chip.",
  "offers": {
    "@type": "Offer",
    "url": "https://yamisattic.com/finds/blue-glass-bud-vase-yat042/",
    "price": "34.00",
    "priceCurrency": "USD",
    "itemCondition": "https://schema.org/UsedCondition",
    "availability": "https://schema.org/InStock"
  }
}
```

4. Test with Google Rich Results Test and Schema Markup Validator. Never mark an eBay-only link as a direct merchant offer or use store feedback as product reviews. After sale retain useful photos and identifying details at the same URL, display Sold, remove the button and use SoldOut if the priced offer remains visible, otherwise remove the offer. Point visitors to comparable stock and signup. Keep useful archives indexed. Avoid redirecting every sold Pin to home.
5. Each month replace one weekly item-writing slot with a guide based on real queries, such as “How to measure a vintage brooch and photograph its clasp.” Link examples both ways. After reliable stock updates, test Google Merchant Center free listings on five eligible direct products only. Match used condition, price, shipping, returns and availability. Pause on stale stock or unresolved diagnostics.

## Treasure Coast discovery

- Start with a Port St. Lucie community group and a Florida glass or pottery collector group. Rotate in Stuart, Fort Pierce or Vero Beach only where relevant. Record group rules and permitted posting dates in Sheets. Never imply a public shop, pickup option or local provenance without confirmation.
- Publish one useful local guide, “What to photograph before asking about a Treasure Coast estate find.” Include a printable-in-browser checklist for marks, hardware, scale and damage. Use the existing sourcing list privately to shortlist consignment shops, estate organizers and vintage dealers. Confirm details before mentioning anyone. Keep sourcing routes private.
- Yamiry can offer a Stuart estate organizer or Fort Pierce vintage dealer the guide for their resource page. Suggested note: “I’m Yamiry in Port St. Lucie. I made a photo checklist for families sorting vintage pieces. Would it help your clients? You’re welcome to share the free guide.” Track referrals, skip paid placements and avoid link swaps.
- **Google Business Profile is on hold for online-only sales.** [Google requires eligible in-person customer contact](https://support.google.com/business/answer/13762416?hl=en). Shipping, a mailbox or an occasional market appearance alone doesn't establish eligibility. If operations change, verify the rules for a staffed storefront or genuine customer visits by the business. Hide a non-customer-facing address for eligible service-area operations. Yamiry verifies ownership, sets accurate hours and category, adds a tagged website link and real photos, then updates monthly. No fake locations or incentivized reviews.

## eBay boundary

[The eBay policy](https://www.ebay.com/help/buying/safety-security/buyer-protection-policy?id=4272) prohibits facilitating off-platform transactions and using transaction contact details to solicit outside sales. **There is no planned eBay-to-site sales funnel.** Build recognition with the same shop name, visual identity and original photography. Let independent searches find the site. On eBay invite people to follow the eBay store and browse eBay listings.

- No domain, QR code, email, phone, social handle, PayPal link, lower direct price or “search for us” prompt intended to move buyers off eBay in listings, photos, profiles, offers or messages. Never cancel to rebook direct.
- Keep eBay order data out of email lists and social targeting. As a conservative packing rule, use only a plain thank-you and eBay follow invitation for eBay orders. Reserve website cards, coupons and signup codes for independently acquired customers. Review existing artwork before use. No new print run.
- If asked for a direct deal on eBay, reply “Thanks for asking. Please use this eBay listing and checkout. I’m happy to answer questions here.”

## Decide with data

Use free Google Analytics 4 with appropriate privacy disclosures and consent controls, Search Console, Pinterest Analytics, Meta Business Suite and a private Google Sheet. Tag external links only, for example `?utm_source=pinterest&utm_medium=organic_social&utm_campaign=weekly_finds&utm_content=yat042_base`. Give each group, partner and creative a separate content code. Never put buyer details in tags.

Record channel, date, minutes, landing page, sessions, item views, checkout clicks, eBay outbound clicks, confirmed signups and attributable paid orders. Count checkout clicks separately from sales. Keep unknown sales unattributed. Use Search Console queries and Pinterest outbound clicks to diagnose traffic, never add those clicks to sessions.

- **Day 7** — test one tagged visit, each event and a sold page. Confirm sitemap discovery and check all scheduled destinations.
- **Day 30** — divide attributable sessions by total channel hours including setup. For example, 18 sessions in 90 minutes gives 12 visits/hour. Also compare sessions reaching an available item per hour. Shift ten minutes from the weakest social channel to the strongest qualified source. If four permitted group posts yield no visits, switch groups or stop.
- **Days 60 and 90** — compare trailing 28-day periods. Give search and Pins time to mature. If impressions rise but clicks stall, test a more specific title or different lead photo. If sold pages receive visits but no onward clicks, place available alternatives above the fold. Derek keeps the two best sources by qualified visits per hour, using signups and verified orders to break ties. Report small samples as inconclusive.

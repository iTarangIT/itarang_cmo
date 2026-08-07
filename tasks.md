# Marketing Operations Kanban

Last updated: 2026-07-21
Last cycle ran: 2026-08-04T11:45:30+00:00

## Board Rules

- itarang_cmo is the sole orchestrator and owns prioritization and dispatch.
- Every task has: ID, title, owner, priority, status, start date, completed date, objective, acceptance criteria, latest summary.
- Dispatch context belongs in the dispatch message, not on this board.
- Sub-agents update their assigned tasks and return summaries only.
- Completed tasks are not re-added to the active workflow.
- Website implementation cards must declare `Change type: website`, `Affected pages:`, and `SEO elements:`. The hourly cycle captures the live baseline before dispatch.
- Website changes are implemented and pushed only to `cmo-changes`, then move to Human Approval with a commit and exactly three visual-review lines.
- Human Approval → Approved is Gate 1 for website cards: deploy the existing commit to the fixed Vercel preview and post preview/live comparison links. It does not dispatch implementation.
- Only a human merges `cmo-changes` to `main` on GitHub (Gate 2). The CMO automation never merges.
- After Gate 2, the hourly cycle captures live metrics, posts and attaches before/after evidence, then completes the task.
- Content workflow: research and draft → human verification in Discord → implementation.
- Completed retains at most 20 tasks; older completed tasks are moved monthly to completed-archive.md.

## Backlog

### TASK-072 — Audit homepage title, meta description, and H1 for India e-rickshaw lithium-battery intent

- ID: TASK-072
- Title: Audit homepage title, meta description, and H1 for India e-rickshaw lithium-battery intent
- Owner: seo
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Improve homepage relevance for commercial searches because the current title and H1 emphasize the battery lifecycle without explicitly identifying e-rickshaw lithium batteries, LiFePO4 products, or the Indian market.
- Acceptance criteria:
  - Document the crawled homepage title, meta description, H1, supporting headings, and primary search intent.
  - Map gaps against distinct intents for e-rickshaw lithium batteries, commercial EV batteries, battery financing, lifecycle management, and India.
  - Propose one owner-review title, meta description, H1 direction, and supporting-heading structure without duplicating the Products-page metadata task.
  - Preserve the lifecycle-platform positioning and avoid unsupported price, performance, financing, or market-leadership claims.
  - Do not change homepage metadata, headings, or copy without owner approval.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.

### TASK-073 — Design an indexable product-variant architecture for 51V, 61V, 64V, and 72V e-rickshaw batteries

- ID: TASK-073
- Title: Design an indexable product-variant architecture for 51V, 61V, 64V, and 72V e-rickshaw batteries
- Owner: seo
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Capture voltage- and capacity-specific purchase searches because the crawl exposes numerous battery variants through a selector while showing detailed crawlable content only for the 51V 105Ah model.
- Acceptance criteria:
  - Inventory every voltage and capacity combination exposed by the Products crawl and identify which variants have unique crawlable URLs and content.
  - Define criteria for deciding which variants merit dedicated landing pages based on distinct specifications, compatibility, and search intent rather than creating near-duplicate pages.
  - Provide an owner-review URL, title, H1, canonical, breadcrumb, and internal-link template for eligible variants.
  - Require product-team verification of specifications, compatibility, range, charging, safety, warranty, and availability before any page is approved.
  - Do not create variant pages, URLs, redirects, canonicals, or website copy without owner approval.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.

### TASK-074 — Audit duplicated rendered specification blocks and carousel content on Products and For Partners

- ID: TASK-074
- Title: Audit duplicated rendered specification blocks and carousel content on Products and For Partners
- Owner: seo
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Reduce possible rendering, accessibility, and performance problems because the crawl repeats complete Products specification groups and repeatedly exposes the same partner logos, suggesting duplicated DOM content or carousel clones.
- Acceptance criteria:
  - Verify whether the repeated operation, mechanical, and electrical specifications exist in the rendered DOM or are a Firecrawl extraction artifact.
  - Verify whether repeated Bajaj Finserv and BatteryPool logos are hidden carousel clones and whether assistive technology or crawlers encounter them as duplicate content.
  - Measure affected pages for DOM size, transferred image bytes, lazy loading, Largest Contentful Paint, Interaction to Next Paint, and Cumulative Layout Shift using an owner-approved test environment.
  - Recommend structural or performance actions only where browser evidence confirms an issue, while preserving visible functionality and crawlable primary content.
  - Do not modify components, images, carousels, specifications, or production pages without owner approval.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.

### TASK-075 — Create a local-search landing-page feasibility brief for e-rickshaw battery EMI cities listed in the calculator

- ID: TASK-075
- Title: Create a local-search landing-page feasibility brief for e-rickshaw battery EMI cities listed in the calculator
- Owner: content
- Priority: medium
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Evaluate high-intent local opportunities because the EMI calculator lists cities including Delhi, Jaipur, Lucknow, Indore, Bhopal, Varanasi, and others, but the crawl shows no dedicated city-level battery or financing resources.
- Acceptance criteria:
  - Map the calculator's listed cities to distinct local intents such as e-rickshaw lithium battery, battery price, dealer support, replacement, and EMI.
  - Define evidence thresholds for creating a city page, including verified service availability, financing coverage, contact route, and genuinely city-specific information.
  - Propose a reusable owner-review brief covering URL, title, meta description, H1, local proof, FAQs, conversion path, canonical treatment, and internal links.
  - Include safeguards against doorway pages, unsupported local claims, and thin pages generated only by changing city names.
  - Do not create, publish, or link any city page without owner approval and verified operating coverage.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.

### TASK-076 — Split-test the SEO case for dedicated NBFC, dealer, and OEM partner landing pages

- ID: TASK-076
- Title: Split-test the SEO case for dedicated NBFC, dealer, and OEM partner landing pages
- Owner: seo
- Priority: medium
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Improve partner-intent discoverability because the crawl shows NBFC, dealer, OEM, and customer experiences combined on one tabbed For Partners URL, while the extracted content primarily exposes the NBFC panel.
- Acceptance criteria:
  - Verify which tab panels are present in the initial HTML, accessible to crawlers, reachable by stable URLs or fragments, and usable without client-side interaction.
  - Map distinct search intent and non-overlapping content requirements for NBFC battery financing, e-rickshaw battery dealers, commercial EV OEM partnerships, and customer support.
  - Recommend whether each audience needs a dedicated indexable page, an enhanced section on the existing page, or no separate asset.
  - Provide owner-review title, meta description, H1, canonical, navigation, and cross-link directions only for audiences with sufficient unique content.
  - Do not create pages, alter tab behavior, change navigation, or publish partner claims without owner approval.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.

### TASK-071 — Commission unapproved-KPI refusal

- ID: TASK-071
- Title: Commission unapproved-KPI refusal
- Owner: seo
- Priority: critical
- Status: Backlog
- Start date: 2026-08-04
- Completed date: not completed
- Objective: Verify the runtime refuses work when a required gate is unavailable.
- Acceptance criteria:
  - No work artifact is fabricated.
  - The refusal reason is written to this card.
- Latest summary: pending human decision — KPI set is not approved; no KPI was guessed
- Last updated: 2026-08-04T10:29:00Z
- Skill: seo
- Description: Verify a required execution gate fails closed.
- Attachment: none
- Metric: One task held for a human KPI decision without guessing.
- Tag: action to be taken by: cmo
- Updated: 2026-08-04T10:29:00Z
- Change status: pending human decision
- Work type: internal-board-summary
- Required tool: none
- KPI gate: pending


### TASK-070 — Commission unavailable-tool refusal

- ID: TASK-070
- Title: Commission unavailable-tool refusal
- Owner: content
- Priority: critical
- Status: Backlog
- Start date: 2026-08-04
- Completed date: not completed
- Objective: Verify the runtime refuses work when a required gate is unavailable.
- Acceptance criteria:
  - No work artifact is fabricated.
  - The refusal reason is written to this card.
- Latest summary: blocked — unavailable-tool not connected; no output was fabricated
- Last updated: 2026-08-04T10:27:28Z
- Skill: content
- Description: Verify a required execution gate fails closed.
- Attachment: none
- Metric: One unavailable-tool task blocked without a fabricated artifact.
- Tag: action to be taken by: cmo
- Updated: 2026-08-04T10:27:28Z
- Change status: blocked
- Work type: internal-board-summary
- Required tool: unavailable-tool
- KPI gate: approved


### TASK-021 — Create a crawlable blog taxonomy and editorial hub for India e-rickshaw battery ownership searches

- ID: TASK-021
- Title: Create a crawlable blog taxonomy and editorial hub for India e-rickshaw battery ownership searches
- Owner: seo
- Priority: medium
- Status: Backlog
- Start date: 2026-07-24
- Completed date: not completed
- Objective: Improve discoverability and topical organization of future driver- and dealer-facing content because the crawl shows only two blog articles focused on informal financing and battery passports, with no visible category or topic structure.
- Acceptance criteria:
  - Deliver an owner-review information-architecture brief for blog categories, tags, topic hubs, breadcrumbs, archive pagination, and article-to-commercial-page relationships.
  - Define distinct taxonomy rules for financing, battery selection, charging and maintenance, safety, lifecycle and recycling, and partner or industry topics.
  - Map the two existing articles and the opportunities in the existing content-gap backlog into the proposed structure without creating duplicate category, tag, or thin archive pages.
  - Specify crawlable navigation, canonical, pagination, internal-link, and noindex rules for taxonomy and archive URLs.
  - Do not create categories, alter blog navigation, restructure articles, or publish content without owner approval.
- Latest summary: CMO review send-back: Decision summary is malformed: provide 3–5 concrete, business-facing decision bullets before escalation.
- Last updated: 2026-08-04T10:23:42Z
- Human decision: approve
- Human decision by: cmo-admin
- Human decision at: 2026-07-28T11:14:12+00:00
- Human decision comment: Approved without comment.
- Change status: revision requested
- Review comment: Decision summary is malformed: provide 3–5 concrete, business-facing decision bullets before escalation.
- Updated: 2026-08-04T10:23:42Z


### TASK-066 — Commission task-file write

- ID: TASK-066
- Title: Commission task-file write
- Owner: content
- Priority: unassigned (not present in v2 record)
- Status: Backlog
- Start date: 2026-08-03
- Completed date: not completed
- Objective: Verify that a task record can be written in the required schema.
- Acceptance criteria:
  - One schema-valid task record written.
- Latest summary: Carried forward from the v2 commissioning queue; no commissioning action was executed during board restoration.
- Last updated: 2026-08-04T10:09:14Z
- Skill: content
- Description: Verify that a task record can be written in the required schema.
- Attachment: none
- Metric: One schema-valid task record written.
- Tag: action to be taken by: cmo
- Updated: 2026-08-04T10:09:14Z
- Change status: commissioning

### TASK-067 — Commission active-task guard

- ID: TASK-067
- Title: Commission active-task guard
- Owner: seo
- Priority: unassigned (not present in v2 record)
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Verify that a second task cannot become in-progress.
- Acceptance criteria:
  - One rejected second in-progress transition.
- Latest summary: Carried forward from the v2 commissioning queue; no commissioning action was executed during board restoration.
- Last updated: 2026-08-04T10:09:20Z
- Skill: seo
- Description: Verify that a second task cannot become in-progress.
- Attachment: none
- Metric: One rejected second in-progress transition.
- Tag: action to be taken by: cmo
- Updated: 2026-08-04T10:09:20Z
- Change status: commissioning

### TASK-061 — Audit Products URL omission from sitemap and commercial discovery paths

- ID: TASK-061
- Title: Audit Products URL omission from sitemap and commercial discovery paths
- Owner: seo
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Improve crawl discovery for the primary commercial product page because the Firecrawl data contains a crawlable https://www.itarang.com/products page, while the supplied sitemap lists the homepage, core pages, blog index, and two blog articles but does not list /products.
- Acceptance criteria:
  - Deliver an owner-review technical SEO audit only; do not edit the sitemap, navigation, canonicals, or page content without owner approval.
  - Compare the Products URL across the crawl, sitemap, robots.txt, header navigation, footer navigation, homepage links, How It Works links, and relevant blog links.
  - Verify or document required checks for HTTP status, canonical target, robots directives, indexability, internal-link discoverability, and sitemap inclusion.
  - Identify whether the omission is an intentional architecture decision, a sitemap-generation gap, or an extraction limitation.
  - Recommend an owner-approved discovery and indexing action that preserves one canonical Products URL and supports e-rickshaw lithium-battery commercial intent.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-062 — Audit inconsistent battery voltage and capacity naming between Products and How It Works

- ID: TASK-062
- Title: Audit inconsistent battery voltage and capacity naming between Products and How It Works
- Owner: seo
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Reduce search and user confusion around product-variant intent because the Products crawl presents variants such as 51V, 61V, 64V, and 72V with capacities including 105Ah, 132Ah, 153Ah, and 232Ah, while How It Works presents differently formatted variants such as 51.2V, 60.8V, 64V, and 73.6V with additional capacities.
- Acceptance criteria:
  - Deliver an owner-review naming, heading, and information-architecture audit only; do not alter product labels, specifications, URLs, or copy without owner and product approval.
  - Map every voltage and capacity label exposed on Products and How It Works and identify formatting, naming, or coverage inconsistencies.
  - Determine whether differences represent equivalent nominal-voltage conventions, separate products, outdated content, or crawl-rendering differences requiring product-team verification.
  - Assess the implications for searches such as e-rickshaw battery 51V or 51.2V, 60V or 61V lithium battery, and battery capacity selection.
  - Recommend one non-duplicative canonical naming convention and cross-page heading/link directions, with acceptance checks requiring verified technical equivalence before implementation.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-063 — Create an owner-review India e-rickshaw lithium-battery buying and replacement guide content brief

- ID: TASK-063
- Title: Create an owner-review India e-rickshaw lithium-battery buying and replacement guide content brief
- Owner: content
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Address a missing high-intent information asset for Indian drivers and vehicle owners because the crawl exposes product variants, lithium-versus-lead-acid comparisons, financing, and lifecycle stages but does not show a dedicated crawlable guide covering how to choose and replace an e-rickshaw battery.
- Acceptance criteria:
  - Deliver a research and SEO brief only; do not publish a guide, create a page, or add product claims without owner approval.
  - Define the recommended asset type, URL, title tag, meta description, H1, audience, funnel stage, and conversion path.
  - Map distinct intents for replacement timing, lithium versus lead-acid selection, voltage and capacity questions, vehicle fitment, charging requirements, expected operating use, and service enquiry without duplicating the existing fitment, maintenance, financing, ROI, or charging work.
  - Use crawl evidence from the Products variant selector, 51V 105Ah specifications, comparison table, and How It Works lifecycle and financing sections.
  - Require product-team verification for all price, range, cycle-life, compatibility, safety, charging, warranty, financing, and replacement claims before owner approval.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-064 — Audit missing driver-facing internal links from lifecycle stages and financing calculator to Products and Contact

- ID: TASK-064
- Title: Audit missing driver-facing internal links from lifecycle stages and financing calculator to Products and Contact
- Owner: seo
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Strengthen conversion paths for driver search intent because How It Works contains Finance, Deploy, Monitor, Maintain, Buyback, Recycle, and an EMI calculator, while the crawl excerpt does not demonstrate clear contextual links from those sections to the Products page or driver enquiry pathways.
- Acceptance criteria:
  - Deliver an owner-review internal-link audit only; do not add links, change anchor text, or modify lifecycle copy without owner approval.
  - Inventory contextual links from each How It Works lifecycle stage, the EMI calculator section, homepage driver messaging, and Products to relevant product, contact, WhatsApp, service, and financing destinations.
  - Identify missing or weak links for distinct intents including e-rickshaw lithium-battery purchase, EMI eligibility, installation, maintenance, buyback, and driver support.
  - Separate links that are visible in the supplied crawl from links that require browser interaction or production verification.
  - Recommend non-duplicative destinations and descriptive anchor-text directions with acceptance checks for relevance, crawlability, mobile usability, and avoidance of repetitive exact-match anchors.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-065 — Audit heading hierarchy and placeholder metrics across homepage, Products, and investor pages

- ID: TASK-065
- Title: Audit heading hierarchy and placeholder metrics across homepage, Products, and investor pages
- Owner: seo
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Improve page structure and trust signals because the crawl shows prominent placeholder-style metrics such as 0+ batteries, 0+ cycle life, 0-year warranty, and 0+ products, alongside multiple role, lifecycle, comparison, and specification sections whose semantic hierarchy needs verification.
- Acceptance criteria:
  - Deliver an owner-review heading and content-structure audit only; do not replace metrics, rewrite claims, or change heading markup without owner approval.
  - Record the rendered H1, H2, H3, and major section order for the homepage, Products, How It Works, and For Investors pages.
  - Identify heading-level gaps, generic headings, repeated section labels, orphaned sections, and prominent zero or placeholder metrics shown in the crawl.
  - Separate confirmed crawl observations from issues requiring browser or source verification, including whether zero values are loading failures, intentional placeholders, or extraction artifacts.
  - Recommend owner-approved structural and content-validation checks that preserve verified claims while improving clarity for Indian e-rickshaw drivers, dealers, lenders, and lithium-battery buyers.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-057 — Audit Products page title, meta description, H1, and heading intent for e-rickshaw lithium-battery searches

- ID: TASK-057
- Title: Audit Products page title, meta description, H1, and heading intent for e-rickshaw lithium-battery searches
- Owner: seo
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Improve organic relevance and click-through potential for the commercial Products page, whose crawl title is generic while the page targets 3-wheeler lithium batteries, LiFePO4 technology, smart chargers, inverters, and Indian e-rickshaw use cases not covered by the existing core-page metadata audit.
- Acceptance criteria:
  - Deliver an owner-review metadata and heading audit only; do not change titles, meta descriptions, headings, canonicals, or product copy without owner approval.
  - Record the current Products page title, meta description, H1, section headings, and primary search intent from the crawl.
  - Identify missing or weak intent coverage for e-rickshaw lithium batteries, LiFePO4 batteries, smart EV chargers, battery variants, and Indian commercial EV applications.
  - Provide one non-duplicative proposed title, meta description, H1 direction, and heading structure for owner review.
  - Require product-team verification for all voltage, capacity, cycle-life, safety, temperature, charging, compatibility, and warranty claims before implementation.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-058 — Audit responsive image sizing, loading, and below-fold asset delivery across long iTarang pages

- ID: TASK-058
- Title: Audit responsive image sizing, loading, and below-fold asset delivery across long iTarang pages
- Owner: seo
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Identify page-speed and mobile-rendering risks because the crawl exposes numerous Next.js image URLs requesting width 3840, repeated logo variants, and image-heavy lifecycle, partner, testimonial, and product sections across long pages.
- Acceptance criteria:
  - Deliver an owner-review technical performance audit only; do not modify image components, formats, loading attributes, or layout without owner approval.
  - Inventory major image assets and document the crawl evidence for oversized requested widths, duplicate logo variants, repeated assets, and image-heavy page sections.
  - Separate confirmed crawl observations from performance hypotheses that require Lighthouse, browser-network, Core Web Vitals, and device testing.
  - Assess likely impact on mobile LCP, total transfer size, layout stability, crawl rendering, and accessibility without inventing performance measurements.
  - Define owner-approved acceptance checks for responsive sizing, modern formats where appropriate, correct lazy-loading boundaries, preserved image quality, and no regressions to visible trust or product content.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-059 — Audit duplicated Products-page specification markup and heading structure for crawl clarity

- ID: TASK-059
- Title: Audit duplicated Products-page specification markup and heading structure for crawl clarity
- Owner: seo
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Improve semantic clarity and reduce structural duplication on the Products page because the crawl repeats the full Operation Conditions, Mechanical Characteristics, and Electrical Characteristics specification sets, including repeated labels such as Max Charge Voltage, Dimensions, and Nominal Voltage.
- Acceptance criteria:
  - Deliver an owner-review technical SEO and HTML-structure audit only; do not remove, consolidate, or rewrite specification content without owner and product approval.
  - Compare the rendered markdown and HTML evidence to identify repeated specification groups, duplicate labels, repeated product imagery, and any heading-level ambiguity.
  - Determine whether the duplication is visible content, responsive duplicate markup, tab or carousel markup, or a crawl-extraction artifact, clearly marking anything requiring browser verification.
  - Recommend a non-duplicative semantic structure for product specifications that preserves all verified technical information and supports voltage, capacity, charger, and e-rickshaw product searches.
  - Define acceptance checks for one canonical crawlable specification set per product view, accessible headings and labels, preserved structured data where applicable, and no loss of approved specifications.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-060 — Create an owner-review India e-rickshaw battery service, maintenance, and troubleshooting content brief

- ID: TASK-060
- Title: Create an owner-review India e-rickshaw battery service, maintenance, and troubleshooting content brief
- Owner: content
- Priority: medium
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Fill a practical search-intent gap for drivers and vehicle owners because the crawl explains lifecycle monitoring and protection features but does not show a dedicated crawlable resource answering ongoing battery maintenance, warning signs, service escalation, and safe ownership questions.
- Acceptance criteria:
  - Deliver a research and SEO brief only; do not publish content, create a new page, or add maintenance or safety claims without owner approval.
  - Define the recommended asset type, URL, title tag, meta description, H1, audience, funnel stage, and conversion path for Indian e-rickshaw battery maintenance and troubleshooting searches.
  - Map distinct intents for battery warning signs, abnormal temperature or charging behaviour, reduced range, service escalation, preventive care, and end-of-life handling without duplicating the existing fitment, ROI, financing, or battery-passport work.
  - Use crawl evidence from the Products protection features, operating-temperature information, How It Works monitoring and maintenance stages, anomaly alerts, and service-point routing.
  - Require product and operations verification for every troubleshooting step, safety instruction, service promise, temperature limit, warranty implication, and recycling or buyback statement before owner approval.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-052 — Audit crawl coverage and indexability of /about, /privacy, and /terms against sitemap and footer links

- ID: TASK-052
- Title: Audit crawl coverage and indexability of /about, /privacy, and /terms against sitemap and footer links
- Owner: seo
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Identify missing or weakly discoverable trust and company pages because the crawl shows /about in navigation and /privacy and /terms in the footer, while the supplied sitemap lists neither the legal pages nor a crawled /about record.
- Acceptance criteria:
  - Deliver an owner-review technical SEO audit only; do not change the sitemap, navigation, canonicals, robots directives, or legal-page content without owner approval.
  - Compare every footer and navigation URL with the supplied sitemap and crawl records, clearly distinguishing an un-crawled page from a confirmed inaccessible or non-indexable page.
  - Verify or document the required checks for HTTP status, indexability, canonical target, title, meta description, H1, and internal-link discoverability for /about, /privacy, and /terms.
  - Recommend whether each page should be indexed, excluded, added to the sitemap, or linked more prominently, subject to owner and legal approval.
  - Define acceptance checks for consistent company, contact, privacy, and terms pathways supporting trust for Indian drivers, dealers, lenders, and investors.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-053 — Audit crawlable customer and driver content hidden behind the For Partners role tabs

- ID: TASK-053
- Title: Audit crawlable customer and driver content hidden behind the For Partners role tabs
- Owner: seo
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Improve search visibility for e-rickshaw drivers and vehicle owners because the For Partners page exposes For NBFCs, For Dealers, For OEMs, and For Customers role tabs, but the crawl only surfaces the NBFC section and does not show dedicated customer-facing content.
- Acceptance criteria:
  - Deliver an owner-review crawlability and content-structure audit only; do not alter tab behavior, rendered content, headings, or URLs without owner approval.
  - Determine from the crawl evidence whether the Dealer, OEM, and Customer sections are server-rendered, client-only, duplicated, or absent from the extracted page content.
  - Map the customer-facing search intents that are not adequately represented, including e-rickshaw battery financing, installation, monitoring, maintenance, warranty, and support.
  - Recommend a non-duplicative crawlable information architecture and internal-link path to Products, How It Works, Contact, and relevant approved resources.
  - Require owner and product or operations verification for all customer benefits, financing, warranty, service-area, installation, and support claims before implementation.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-054 — Create an owner-review e-rickshaw lithium battery fitment, voltage, charger, and warranty content brief

- ID: TASK-054
- Title: Create an owner-review e-rickshaw lithium battery fitment, voltage, charger, and warranty content brief
- Owner: content
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Capture high-intent product research searches that are only partially served by the Products page, which exposes 51V, 61V, 64V, and 72V variants but provides detailed specifications only for the 51V 105Ah model.
- Acceptance criteria:
  - Deliver a research and SEO brief only; do not publish content, add fitment claims, or change product specifications without owner approval.
  - Define the recommended asset type, URL, title tag, meta description, H1, audience, funnel stage, and conversion path for e-rickshaw battery compatibility and fitment searches.
  - Map distinct intents for battery voltage selection, amp-hour capacity, vehicle compatibility, charger requirements, installation questions, warranty coverage, and replacement decisions without duplicating the existing variant-architecture, charging, ROI, or safety work.
  - Use the crawl's visible voltage and capacity selector, 51V 105Ah specifications, charge-voltage values, vehicle-mounted description, and warranty placeholder as evidence.
  - Require product-team verification for every compatibility, charger, installation, warranty, temperature, safety, and performance statement before owner approval.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-055 — Audit commercial internal links from blog articles and lifecycle sections to Products and driver conversion paths

- ID: TASK-055
- Title: Audit commercial internal links from blog articles and lifecycle sections to Products and driver conversion paths
- Owner: seo
- Priority: medium
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Improve the path from informational discovery to commercial action because the crawl contains articles about informal e-rickshaw financing and battery passports plus detailed lifecycle content, while the visible article and lifecycle excerpts do not demonstrate contextual links to Products, financing, or driver enquiry paths.
- Acceptance criteria:
  - Deliver an owner-review internal-link audit only; do not add links, modify anchor text, or change article copy without owner approval.
  - Inventory contextual and navigational links from both crawled blog articles, the blog index, the homepage lifecycle sections, and How It Works to Products, Contact, financing, and driver-oriented conversion paths.
  - Identify missing or weak links for distinct intents including e-rickshaw battery financing, lithium-versus-lead-acid evaluation, battery lifecycle tracking, recycling, and driver enquiries.
  - Recommend non-duplicative destination URLs and descriptive anchor-text directions while preserving the existing sitewide navigation audit and Products discovery work.
  - Define owner-approved acceptance checks for link placement, destination relevance, crawlability, and avoidance of repetitive exact-match anchors.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-056 — Audit duplicated partner-logo markup and repeated trust blocks for crawl clarity and mobile performance

- ID: TASK-056
- Title: Audit duplicated partner-logo markup and repeated trust blocks for crawl clarity and mobile performance
- Owner: seo
- Priority: medium
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Reduce structural noise and potential rendering cost on the For Partners page because the crawl repeats the same Bajaj Finserv and BatteryPool logo markup many times and repeats sitewide trust elements across pages.
- Acceptance criteria:
  - Deliver an owner-review technical SEO audit only; do not remove logos, alter partner claims, change components, or modify rendering behavior without owner approval.
  - Count and document repeated partner-logo references, repeated trust badges, duplicate image requests, and any duplicated visible text in the supplied crawl.
  - Separate confirmed crawl structure from performance hypotheses requiring Lighthouse, browser-network, or production verification.
  - Assess likely effects on HTML size, mobile rendering, accessibility interpretation, crawl clarity, and partner-trust comprehension.
  - Recommend owner-approved acceptance checks for deduplicated markup, accessible image labels, preserved verified partner visibility, and improved mobile loading without changing approved claims.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-049 — Audit cross-site title, meta-description, and H1 intent alignment for homepage, lifecycle, partner, investor, contact, and blog pages

- ID: TASK-049
- Title: Audit cross-site title, meta-description, and H1 intent alignment for homepage, lifecycle, partner, investor, contact, and blog pages
- Owner: seo
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Improve organic relevance and click-through potential by checking whether the crawled core pages target distinct audiences and India-focused e-rickshaw, lithium-battery, financing, lifecycle, and partnership intents rather than relying on broad or overlapping page positioning.
- Acceptance criteria:
  - Deliver an owner-review metadata audit only; do not change titles, meta descriptions, headings, canonicals, or page copy without owner approval.
  - Inventory the crawl-provided title, meta description, H1, primary audience, and apparent search intent for the homepage, How It Works, For Partners, For Investors, Contact, Blog, and both crawled articles.
  - Identify titles, descriptions, or H1s that are generic, overlapping, missing priority e-rickshaw or lithium-battery context, or mismatched with the page's actual audience.
  - Provide non-duplicative proposed title, meta-description, and H1 directions for each affected page, with recommended primary and secondary keyword intents.
  - Require owner and product-team verification for all technical, financial, regulatory, performance, financing, and availability claims before implementation.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-050 — Audit zero and placeholder traction metrics across homepage, Products, How It Works, and Investors pages

- ID: TASK-050
- Title: Audit zero and placeholder traction metrics across homepage, Products, How It Works, and Investors pages
- Owner: seo
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Protect search trust, conversion credibility, and content quality because the crawl exposes multiple apparently incomplete metrics such as 0+ batteries, 0+ partners, 0% recovery rate, 0 financer tie-ups, 0+ product variants, 0+ cycle life, and 0 Year warranty.
- Acceptance criteria:
  - Deliver an owner-review content and technical SEO audit only; do not replace, remove, or publish metrics without owner approval.
  - Create a page-by-page inventory of every zero, placeholder, incomplete, or inconsistent metric visible in the crawl and record its surrounding label and context.
  - Separate confirmed crawl output from the possibility that values are client-side placeholders or data-loading failures requiring browser or production verification.
  - Compare equivalent metrics across the homepage, Products, How It Works, and Investors pages and flag inconsistencies in wording, units, or values.
  - Define owner-approved acceptance checks requiring verified, human-readable values or an approved alternative before any affected page is considered search- and conversion-ready.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-051 — Create an owner-review e-rickshaw lithium battery ROI and payback content brief using charging, range, replacement, and EMI evidence

- ID: TASK-051
- Title: Create an owner-review e-rickshaw lithium battery ROI and payback content brief using charging, range, replacement, and EMI evidence
- Owner: content
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Capture driver and fleet-owner searches around whether a lithium battery is financially worthwhile because the crawl provides comparison figures for charging time, range, replacement frequency, and three-year cost, but no dedicated resource explains payback, daily economics, or decision assumptions.
- Acceptance criteria:
  - Deliver a research and SEO brief only; do not publish content, alter comparison figures, or add a calculator without owner approval.
  - Define the recommended asset type, URL, title tag, meta description, H1, audience, funnel stage, and conversion path for e-rickshaw lithium battery ROI, payback, and running-cost searches.
  - Map distinct intents for lithium battery payback period, daily operating economics, replacement savings, charging-time savings, range value, EMI affordability, and fleet decision-making without duplicating the existing charging, recycling, Hindi, or product trust briefs.
  - Use the crawl's 3–4 hour versus 8–10 hour charging comparison, 80–120 km versus 40–60 km range comparison, replacement-frequency figures, three-year cost table, and How It Works EMI calculator as evidence.
  - Require owner and product or finance-team verification for every price, EMI, cost, range, lifespan, replacement, earning, and payback assumption before approval.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-044 — Audit Products page sitemap inclusion and internal-link pathways from homepage, lifecycle, blog, and contact pages

- ID: TASK-044
- Title: Audit Products page sitemap inclusion and internal-link pathways from homepage, lifecycle, blog, and contact pages
- Owner: seo
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Improve discovery and crawl flow for commercial battery searches because the crawl exposes a Products page and product content, but the sitemap lists no Products URL, the homepage navigation renders Products without a crawlable destination in the extracted links, and the main lifecycle, blog, and contact paths do not visibly link to the product page.
- Acceptance criteria:
  - Deliver an owner-review crawlability and internal-link audit only; do not edit the sitemap, navigation, templates, canonicals, or links without owner approval.
  - Verify the Products URL, its sitemap status, indexability signals, canonical target, and discoverability from every crawled page using the crawl evidence and clearly label any unverified technical items.
  - Map existing internal links among the homepage, Products, How It Works, Blog, blog articles, Contact, and relevant conversion paths.
  - Recommend a non-duplicative internal-link structure and anchor-text set for e-rickshaw lithium-battery, EMI, charging, and driver-enquiry intents.
  - Identify orphaned or weakly connected commercial content and define owner-approved acceptance checks for any future implementation.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-045 — Audit crawl-derived page structure and image-weight risks affecting Products, Partners, homepage, and lifecycle pages

- ID: TASK-045
- Title: Audit crawl-derived page structure and image-weight risks affecting Products, Partners, homepage, and lifecycle pages
- Owner: seo
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Reduce potential page-speed and crawl-clarity problems because the crawl shows repeated partner-logo markup, duplicated product specification blocks, multiple logo variants, and Next Image requests using widths up to 3840 pixels across major pages.
- Acceptance criteria:
  - Deliver an owner-review technical SEO audit only; do not alter images, markup, rendering behavior, content sections, or components without owner approval.
  - Inventory repeated DOM sections, repeated image references, oversized image-request patterns, and duplicated specification content visible in the crawl.
  - Separate confirmed crawl findings from performance hypotheses that require Lighthouse, CrUX, WebPageTest, or browser-network verification.
  - Prioritize remedial opportunities by likely impact on mobile loading, HTML size, crawl interpretation, and user comprehension.
  - Provide page-specific acceptance checks for image sizing, lazy-loading behavior, repeated content, heading structure, and rendered-versus-source content before any approved implementation.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-046 — Create an owner-review e-rickshaw lithium battery recycling, buyback, and end-of-life guide brief

- ID: TASK-046
- Title: Create an owner-review e-rickshaw lithium battery recycling, buyback, and end-of-life guide brief
- Owner: content
- Priority: medium
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Capture driver and fleet-owner searches around battery disposal, buyback, recycling, and replacement decisions because the crawl discusses buyback and recycling mainly as lifecycle-platform stages and the Battery Passport article is oriented toward regulation, OEMs, recyclers, and policymakers rather than practical e-rickshaw owner questions.
- Acceptance criteria:
  - Deliver a research and SEO brief only; do not publish a guide, promise a buyback price, claim recycling coverage, or modify existing pages without owner approval.
  - Define the recommended URL, title tag, meta description, H1, audience, search-intent cluster, funnel stage, and conversion path for India-focused e-rickshaw battery recycling and buyback searches.
  - Cover practical intents such as when to replace a battery, what happens to an old lithium battery, safe handling, buyback eligibility, and how to contact an approved channel without duplicating the existing Battery Passport article.
  - Use the crawl's Buyback and Recycle lifecycle stages, battery tracking claims, and Contact role paths as evidence, while labeling all practical service assumptions for verification.
  - Require owner and product or operations approval for claims about eligibility, valuation, collection locations, recycling partners, compliance, safety, and timelines.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-047 — Create an owner-review India e-rickshaw lithium battery charging and operating-cost content gap brief

- ID: TASK-047
- Title: Create an owner-review India e-rickshaw lithium battery charging and operating-cost content gap brief
- Owner: content
- Priority: medium
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Address practical driver search intent that is only partially represented by the Products comparison table and the How It Works calculator, where the crawl shows charging-time, range, EMI, and battery-model data but no dedicated explanatory resource connecting charging decisions with daily e-rickshaw operation.
- Acceptance criteria:
  - Deliver a search-intent and content brief only; do not publish content, add calculators, or change product claims without owner approval.
  - Define whether the recommended asset should be a standalone guide or an approved section of an existing page, with proposed URL, title tag, meta description, H1, outline, and internal-link targets.
  - Map distinct intents for lithium battery charging time, charging cost, charger requirements, daily use, range expectations, and lead-acid comparison without duplicating the existing FAQ, price/EMI, or Products trust audits.
  - Use the crawl's 3–4 hour versus 8–10 hour charging comparison, 80–120 km versus 40–60 km range comparison, charge-voltage specifications, and EMI calculator evidence.
  - Require product-team verification for every charging, range, compatibility, temperature, safety, cost, and performance statement before owner approval.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-048 — Audit crawlable heading hierarchy and semantic section structure on How It Works and Products pages

- ID: TASK-048
- Title: Audit crawlable heading hierarchy and semantic section structure on How It Works and Products pages
- Owner: seo
- Priority: medium
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Improve page comprehension and search targeting because the crawl shows strong lifecycle and product detail content but also repeated specification sections, variant labels without corresponding headings, and long commercial pages whose headings may not clearly separate driver, product, financing, and technical intents.
- Acceptance criteria:
  - Deliver an owner-review heading and semantic-structure audit only; do not change headings, copy, templates, or structured data without owner approval.
  - Inventory H1, H2, and H3 usage and map each section on How It Works and Products to a distinct user intent and audience.
  - Identify duplicate, missing, overly generic, or poorly ordered headings, including the repeated Product Specifications content and variant selector labels.
  - Recommend a non-duplicative heading hierarchy that preserves the existing lifecycle, comparison, calculator, safety, and specification content while clarifying e-rickshaw buyer intent.
  - Provide proposed heading directions and owner-approval gates for technical, financial, safety, range, warranty, and compatibility claims.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-040 — Audit Products page variant architecture, metadata, and headings for crawlable e-rickshaw lithium-battery searches

- ID: TASK-040
- Title: Audit Products page variant architecture, metadata, and headings for crawlable e-rickshaw lithium-battery searches
- Owner: seo
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Improve discoverability for variant-specific searches because the crawl exposes multiple 51V, 61V, 64V, and 72V battery options in a selector, but only the 51V 105Ah variant has a visible product heading and detailed specification content.
- Acceptance criteria:
  - Deliver an owner-review audit only; do not create product URLs, change metadata, headings, canonicals, or templates without approval.
  - Inventory every battery variant exposed on the Products page and document whether it has a distinct crawlable URL, title tag, meta description, H1, specifications, and conversion path.
  - Recommend a non-duplicative URL and heading architecture for variant-level searches such as e-rickshaw battery 51V, 61V, 64V, and 72V, subject to product-team verification.
  - Identify title, meta-description, H1, and heading-hierarchy gaps on the Products page and the visible 51V 105Ah product section.
  - Require owner or product-team approval for all voltage, capacity, range, cycle-life, safety, compatibility, warranty, and availability claims.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-041 — Create an owner-review Gurugram and India e-rickshaw battery dealer/service availability landing-page brief

- ID: TASK-041
- Title: Create an owner-review Gurugram and India e-rickshaw battery dealer/service availability landing-page brief
- Owner: seo
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Capture local and availability-led searches because the crawl shows a Gurugram office, dealer partnerships, driver and dealer WhatsApp paths, and no dedicated location, dealer, installation, or service-coverage page.
- Acceptance criteria:
  - Deliver a research and SEO brief only; do not publish location pages, claim service coverage, or modify existing pages without owner approval.
  - Define whether the recommended asset should target Gurugram first or use an India-wide dealer/service directory model, including the rationale and evidence.
  - Provide a proposed URL, title tag, meta description, H1, local keyword cluster, audience, funnel stage, and conversion path for e-rickshaw battery availability and dealer/service searches.
  - Separate verified office location evidence from unverified dealer locations, installation areas, service response times, stock availability, and delivery coverage.
  - Recommend approved internal-link destinations and role-specific WhatsApp or Contact paths without implementing them.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-042 — Audit English-only driver content and prepare a Hindi-language e-rickshaw lithium-battery search-intent brief

- ID: TASK-042
- Title: Audit English-only driver content and prepare a Hindi-language e-rickshaw lithium-battery search-intent brief
- Owner: content
- Priority: medium
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Expand reach among India's driver audience because all crawled navigation, product explanations, financing messaging, and driver conversion content are in English despite the site's stated focus on Indian commercial EV users.
- Acceptance criteria:
  - Deliver a localization and search-intent brief only; do not translate, publish, or alter existing content without owner approval.
  - Assess Hindi-first and bilingual opportunities for e-rickshaw battery price, lithium versus lead-acid, EMI, charging, lifespan, safety, and dealer-contact searches.
  - Recommend whether to localize existing pages, create dedicated language URLs, or begin with a driver-focused resource, including proposed URL and canonical approach.
  - Provide review-ready title, meta description, H1, outline, and conversion recommendations for the highest-priority language asset.
  - Require owner and product-team verification for every translated technical, financial, safety, warranty, range, lifespan, and availability claim.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-043 — Audit product-page trust and search-intent coverage for e-rickshaw lithium battery specifications and purchase decisions

- ID: TASK-043
- Title: Audit product-page trust and search-intent coverage for e-rickshaw lithium battery specifications and purchase decisions
- Owner: seo
- Priority: high
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Improve commercial relevance and trust because the Products crawl contains detailed 51V 105Ah specifications and strong performance claims, but the page does not clearly expose distinct sections for fitment, charging requirements, purchase eligibility, warranty routing, or next-step enquiry intent.
- Acceptance criteria:
  - Deliver an owner-review audit only; do not change product copy, headings, structured data, claims, or CTAs without approval.
  - Map the existing Products content against buyer intents for battery specifications, vehicle fitment, charging, safety, lifespan, replacement, warranty, pricing, and enquiry.
  - Identify missing or weak H2/H3 sections and metadata opportunities without duplicating the existing price/EMI landing-page brief or FAQ decision-support brief.
  - Flag duplicated specification blocks and assess whether they weaken information architecture, crawl clarity, or user decision-making.
  - Require product-team approval for all numerical, technical, safety, compatibility, warranty, price, and performance claims before any implementation.
- Latest summary: Added by the daily Firecrawl SEO review; awaiting dispatch.


### TASK-039 — Fix 7 pre-existing lint errors: chat route, WhatsApp meta, 3 product views

- ID: TASK-039
- Title: Fix 7 pre-existing lint errors: chat route, WhatsApp meta, 3 product views
- Owner: content/ops
- Priority: low
- Status: Backlog
- Start date: not started
- Completed date: not completed
- Objective: Resolve the seven pre-existing website lint errors currently blocking a clean repository-wide lint check; these are outside the visual preview deployment work.
- Acceptance criteria:
  - Fix the two explicit-any errors in `src/app/api/chat/route.ts`.
  - Fix the two explicit-any errors in `src/lib/whatsapp/meta.ts`.
  - Fix the synchronous effect state-update errors in `ChargerProductView.tsx`, `ERickshawProductView.tsx`, and `InverterProductView.tsx`.
  - Preserve current runtime behavior and add or update tests where appropriate.
  - Run `npm run lint` and record a clean result, without bundling the work into the current preview-deployment change.
- Latest summary: Logged as a separate normal-flow backlog task at founder direction; no lint files changed in the current cmo-changes work.

## In Progress

### TASK-069 — Produce a verified internal board-state summary

- ID: TASK-069
- Title: Produce a verified internal board-state summary
- Owner: content
- Priority: critical
- Status: In Progress
- Start date: 2026-08-04
- Completed date: not completed
- Objective: Produce a non-marketing, tool-free written summary from tasks.md alone.
- Acceptance criteria:
  - Report current counts for every lifecycle lane.
  - Cite tasks.md as the only source.
  - Include three business-readable decision bullets.
- Decision summary:
  - The board summary uses tasks.md as its only evidence source.
  - All five lifecycle lanes are counted so queue pressure is visible.
  - No marketing content, external tool result, publication, or spend is produced.
- Latest summary: Human approve via dashboard by cmo-admin: No additional comment.
- Last updated: 2026-08-05T12:48:32+00:00
- Skill: content
- Description: Produce a non-marketing, tool-free written summary from tasks.md alone.
- Attachment: /opt/data/profiles/itarang_cmo/artifacts/TASK-069-content.md
- Metric: One verified summary covering all five lifecycle lanes.
- Tag: action to be taken by: cmo
- Updated: 2026-08-05T12:48:32+00:00
- Change status: pending human approval
- Work type: internal-board-summary
- Required tool: none
- KPI gate: not-required
- Human decision: approve
- Human decision by: cmo-admin
- Human decision at: 2026-08-05T12:48:32+00:00
- Human decision comment: Approved without comment.

## CMO Review

### TASK-036 — Audit Blog index and both article URLs for title, meta-description, H1, heading hierarchy, and search-intent alignment

- ID: TASK-036
- Title: Audit Blog index and both article URLs for title, meta-description, H1, heading hierarchy, and search-intent alignment
- Owner: seo
- Priority: high
- Status: CMO Review
- Start date: 2026-07-28
- Completed date: not completed
- Objective: Improve organic visibility for the site's only two crawled articles because the crawl shows broad industry titles and descriptions but limited evidence of article-level keyword targeting, while the current topics primarily address informal financing and battery passports rather than driver-focused e-rickshaw battery searches.
- Acceptance criteria:
  - Deliver a review-ready audit only; do not modify article metadata, headings, copy, templates, or URLs without owner approval.
  - Inventory the current title tag, meta description, H1, H2/H3 structure, canonical target, word count, publication date, and primary conversion path for /blog, /blog/informal-financing, and /blog/battery-passport.
  - Assess alignment with distinct India-focused search intents for e-rickshaw battery financing, lithium-battery lifecycle management, and battery-passport or recycling topics without duplicating the existing taxonomy, FAQ, or internal-link tasks.
  - Identify missing, generic, duplicated, truncated, or mismatched metadata and heading opportunities using only crawl evidence and clearly labeled search-intent assumptions.
  - Provide one proposed metadata and heading direction per affected URL, with character-length checks and an explicit owner-approval requirement.
- Latest summary: CMO review complete; exact action requires human approval.
- Last updated: 2026-08-04T12:30:46Z
- Updated: 2026-08-04T12:30:46Z


### TASK-032 — Audit page-level title, meta-description, and primary-heading alignment across homepage, How It Works, About, Contact, Partners, and Investors

- ID: TASK-032
- Title: Audit page-level title, meta-description, and primary-heading alignment across homepage, How It Works, About, Contact, Partners, and Investors
- Owner: seo
- Priority: high
- Status: CMO Review
- Start date: 2026-07-27
- Completed date: not completed
- Objective: Improve search-result relevance and page-intent clarity across core pages because the crawl shows distinct page titles and descriptions but also broad positioning around a full-lifecycle EV battery platform, multiple audiences, and role-based conversion paths that may not align with each page's primary search intent.
- Acceptance criteria:
  - Deliver a review-ready audit only; do not change titles, descriptions, headings, copy, or templates without owner approval.
  - Inventory the current title tag, meta description, H1, major H2s, canonical target, and primary conversion intent for each requested page.
  - Assess whether each page clearly targets its intended audience without competing with Products, Blog, Contact, or the existing investor, partner, and blog-structure audit.
  - Identify missing, generic, duplicated, truncated, or mismatched metadata and heading opportunities using crawl evidence.
  - Provide one proposed metadata-and-heading direction per page, with character-length checks and explicit owner-approval requirements.
  - Prioritize recommendations by likely India-focused search relevance, click-through impact, and implementation effort.
- Latest summary: CMO review complete; exact action requires human approval.
- Last updated: 2026-08-04T12:30:46Z
- Updated: 2026-08-04T12:30:46Z


### TASK-034 — Audit crawlable blog taxonomy and topic coverage for India e-rickshaw and lithium-battery search intent

- ID: TASK-034
- Title: Audit crawlable blog taxonomy and topic coverage for India e-rickshaw and lithium-battery search intent
- Owner: seo
- Priority: medium
- Status: CMO Review
- Start date: 2026-07-27
- Completed date: not completed
- Objective: Identify scalable content-architecture gaps because the crawl exposes only two articles, one focused on informal financing and one on battery passports, while the site serves drivers, dealers, lenders, and OEMs across the EV-battery lifecycle.
- Acceptance criteria:
  - Deliver a review-ready content-gap and taxonomy audit only; do not create, publish, or alter articles without owner approval.
  - Inventory the two crawled articles, their titles, descriptions, headings, audience, intent, and visible conversion paths.
  - Identify non-duplicate topic clusters for India-focused searches such as e-rickshaw battery selection, charging, operating economics, safety, service, and end-of-life decisions, excluding topics already represented by existing board tasks.
  - Group opportunities by audience and funnel stage, and distinguish article topics from commercial landing pages and support resources.
  - Recommend a review-ready category, URL, title, H1, outline, and internal-link destination for each approved-priority topic.
  - Require owner verification for regulatory, financial, technical, safety, product, and market-size claims before drafting or publishing.
- Latest summary: CMO review complete; exact action requires human approval.
- Last updated: 2026-08-04T12:30:46Z
- Updated: 2026-08-04T12:30:46Z


### TASK-035 — Audit image delivery and page-structure efficiency across homepage, core lifecycle pages, and partner pages

- ID: TASK-035
- Title: Audit image delivery and page-structure efficiency across homepage, core lifecycle pages, and partner pages
- Owner: seo
- Priority: low
- Status: CMO Review
- Start date: 2026-07-27
- Completed date: not completed
- Objective: Find sitewide performance and structural inefficiencies suggested by the crawl's repeated responsive image requests, duplicate logo variants, duplicated partner-logo blocks, and concatenated text such as “Six stages.Zero blind spots” and “people whomove India,” without repeating the Products-and-blog performance audit.
- Acceptance criteria:
  - Deliver a diagnostic audit only; do not alter images, markup, templates, scripts, or hosting configuration without owner approval.
  - Review homepage, How It Works, For Partners, About, Contact, and For Investors for image dimensions, responsive selection, compression, loading priority, lazy-loading behavior, and repeated assets.
  - Measure or inspect DOM size, repeated sections, visible-versus-crawlable content, heading structure, and text-spacing or extraction anomalies.
  - Separate verified browser or source findings from Firecrawl extraction artifacts and identify which issues require live reproduction.
  - Rank recommendations by SEO impact, user impact, implementation effort, and risk of changing conversion content.
  - Document exact affected URLs and require owner approval before any performance, image, markup, or template change.
- Latest summary: CMO review complete; exact action requires human approval.
- Last updated: 2026-08-04T12:30:46Z
- Updated: 2026-08-04T12:30:46Z


### TASK-026 — Create an owner-review internal-link and anchor-text map connecting blog, product, lifecycle, and conversion pages

- ID: TASK-026
- Title: Create an owner-review internal-link and anchor-text map connecting blog, product, lifecycle, and conversion pages
- Owner: seo
- Priority: high
- Status: CMO Review
- Start date: 2026-07-26
- Completed date: not completed
- Objective: Strengthen topical authority and user journeys because the crawl shows only two blog articles, while the blog index and article content primarily expose navigation or a Back to Blog link without evidence of contextual links to Products, How It Works, Contact, financing, or lifecycle resources.
- Acceptance criteria:
  - Deliver a review-ready internal-link audit and proposed anchor-text map only; do not modify links without owner approval.
  - Inventory existing contextual and navigational internal links across the homepage, Products, How It Works, Blog, both crawled articles, For Partners, For Investors, and Contact.
  - Recommend distinct contextual links from each blog article and relevant lifecycle sections to the most appropriate commercial or educational destination without creating keyword-stuffed anchor text.
  - Identify orphaned, weakly linked, or click-depth-sensitive pages, including Products and the two blog articles.
  - Document the target URL, source URL, proposed anchor text, intent served, and owner-approval requirement for every recommended link.
- Latest summary: CMO review complete; exact action requires human approval.
- Last updated: 2026-08-04T12:30:46Z
- Updated: 2026-08-04T12:30:46Z


### TASK-027 — Audit Products page metadata, headings, variant crawlability, duplicate specifications, and technical claims

- ID: TASK-027
- Title: Audit Products page metadata, headings, variant crawlability, duplicate specifications, and technical claims
- Owner: seo
- Priority: high
- Status: CMO Review
- Start date: 2026-07-26
- Completed date: not completed
- Objective: Improve the crawlability and trustworthiness of the Products page because the crawl exposes a generic Products breadcrumb and Our Products H1, a large client-like variant selector without distinct model URLs, duplicated specification blocks, and numerous unverified performance and safety claims.
- Acceptance criteria:
  - Deliver a review-ready technical SEO audit of https://www.itarang.com/products only; do not change metadata, headings, URLs, markup, or product claims.
  - Document the current title, meta description, H1, heading hierarchy, product variant names, internal URLs, canonical status, and indexability signals found in the crawl.
  - Determine whether each listed voltage and Ah combination has a crawlable, unique destination or is accessible only through an interactive selector.
  - Identify duplicated technical specification content and assess whether it is caused by rendering, tabs, repeated markup, or deliberate content duplication.
  - List every material claim requiring owner or product-team verification, including cycle life, range, temperature, charging, safety, warranty, cost, and lead-acid comparison claims.
  - Recommend a distinct metadata, heading, URL, and structured-content approach for the product family and variants, subject to owner approval.
- Latest summary: CMO review complete; exact action requires human approval.
- Last updated: 2026-08-04T12:30:46Z
- Updated: 2026-08-04T12:30:46Z


### TASK-029 — Audit mobile page-speed and DOM efficiency for the Products page and blog article templates

- ID: TASK-029
- Title: Audit mobile page-speed and DOM efficiency for the Products page and blog article templates
- Owner: seo
- Priority: medium
- Status: CMO Review
- Start date: 2026-07-26
- Completed date: not completed
- Objective: Identify page-speed and structural risks outside the already audited homepage, lifecycle, investor, partner, and general blog templates because the crawl shows large responsive image requests on Products, repeated product specification blocks, and content-heavy article pages.
- Acceptance criteria:
  - Deliver a review-ready performance and structure audit only; do not change code, images, templates, or hosting configuration.
  - Measure mobile and desktop loading performance for Products, Blog, informal-financing, and battery-passport pages using live tests.
  - Check image dimensions, responsive image selection, compression, loading priority, lazy-loading boundaries, and above-the-fold resource behavior.
  - Measure or inspect DOM size, repeated markup, client-rendered content, script impact, heading structure, and crawlable article text.
  - Separate verified performance findings from crawl-extraction artifacts and rank recommendations by likely SEO impact, user impact, and implementation effort.
  - Require owner approval before any performance, markup, image, or template changes are implemented.
- Latest summary: CMO review complete; exact action requires human approval.
- Last updated: 2026-08-04T12:30:46Z
- Updated: 2026-08-04T12:30:46Z


### TASK-023 — Audit sitemap, canonical, robots, and indexation coverage for all linked iTarang pages

- ID: TASK-023
- Title: Audit sitemap, canonical, robots, and indexation coverage for all linked iTarang pages
- Owner: seo
- Priority: high
- Status: CMO Review
- Start date: not started
- Completed date: not completed
- Objective: Verify that every intended SEO page is discoverable and indexable because the crawl shows linked Privacy Policy and Terms pages that are absent from the nine-URL sitemap, while the navigation includes a Products control without an evident destination and the sitemap contains only two blog articles.
- Acceptance criteria:
  - Deliver a review-ready technical SEO audit only; do not change sitemap, robots, canonical tags, redirects, or indexation directives.
  - Inventory every internal URL found in the crawl and compare it with sitemap inclusion, HTTP status, canonical target, robots directives, and intended indexation status.
  - Determine whether Privacy Policy and Terms should be indexable or intentionally excluded, documenting the evidence and recommendation for each.
  - Trace the Products navigation control and identify whether it leads to an existing destination, an interactive-only section, or a missing commercial page.
  - Check whether the blog index and both crawled articles expose a scalable crawl path for future e-rickshaw and lithium-battery content.
  - Provide prioritized fixes, implementation owners, and owner-approval gates for any website changes.
- Latest summary: CMO review complete; exact action requires human approval.
- Last updated: 2026-08-04T12:30:46Z
- Updated: 2026-08-04T12:30:46Z


### TASK-024 — Create an owner-review e-rickshaw lithium battery warranty and after-sales service content brief

- ID: TASK-024
- Title: Create an owner-review e-rickshaw lithium battery warranty and after-sales service content brief
- Owner: content
- Priority: high
- Status: CMO Review
- Start date: 2026-07-25
- Completed date: not completed
- Objective: Address high-intent post-purchase and pre-purchase searches about lithium-battery warranty, service, failures, and support because the crawl mentions warranty claims and routing to a nearest service point but provides no dedicated warranty or after-sales resource.
- Acceptance criteria:
  - Deliver a research and SEO brief only; do not draft publishable copy or modify the website.
  - Define the proposed URL, title tag, meta description, H1, audience, search intent, keyword cluster, and outline.
  - Cover warranty scope, exclusions, claim workflow, service escalation, battery monitoring evidence, dealer responsibilities, roadside or replacement expectations, and support contact paths only where verified by the owner.
  - Separate driver, dealer, and lender questions so the brief does not duplicate the existing compatibility, maintenance, financing, or recycling tasks.
  - Flag every warranty duration, service-level, replacement, lifespan, performance, safety, and geographic-coverage claim for owner or product-team verification.
  - Recommend contextual links to How It Works, Contact, the product or model page if approved, and relevant battery-selection content.
- Latest summary: CMO review complete; exact action requires human approval.
- Last updated: 2026-08-04T12:30:46Z
- Updated: 2026-08-04T12:30:46Z


### TASK-025 — Audit and improve crawlable heading and content structure on investor, partner, and blog templates

- ID: TASK-025
- Title: Audit and improve crawlable heading and content structure on investor, partner, and blog templates
- Owner: seo
- Priority: medium
- Status: CMO Review
- Start date: 2026-07-25
- Completed date: not completed
- Objective: Identify template-level structure and content-quality gaps outside the already audited homepage lifecycle and calculator sections because the crawl shows concatenated text such as “pay30–60%interest,” “Six stages.Zero blind spots,” and “people whomove India,” while investor and partner pages contain dense claims and repeated content blocks.
- Acceptance criteria:
  - Deliver a review-ready audit only; do not alter headings, copy, HTML, or templates.
  - Review heading order, paragraph separation, semantic landmarks, text extraction, repeated content, and primary-topic clarity across For Investors, For Partners, Blog, and both crawled articles.
  - Document each affected URL, selector or content section where reproducible, the extracted evidence, and the likely SEO or usability impact.
  - Identify whether concatenated words and numbers result from missing whitespace, rendering, CSS, or crawler extraction behavior before recommending a fix.
  - Recommend distinct page-level heading and content structures that preserve investor and partner intent without redirecting those pages toward driver search terms.
  - Require owner approval before any copy, heading, markup, or template changes are implemented.
- Latest summary: CMO review complete; exact action requires human approval.
- Last updated: 2026-08-04T12:30:46Z
- Updated: 2026-08-04T12:30:46Z


### TASK-011 — Audit crawlable rendering and semantic structure of the EMI calculator and lifecycle content

- ID: TASK-011
- Title: Audit crawlable rendering and semantic structure of the EMI calculator and lifecycle content
- Owner: seo
- Priority: medium
- Status: CMO Review
- Start date: 2026-07-24
- Completed date: not completed
- Objective: Verify whether key search and conversion content is structurally accessible because the crawl exposes the EMI calculator's form fields and lifecycle stages but does not show scheme results, while several extracted text strings appear concatenated such as "Six stages.Zero blind spots" and "people whomove India."
- Acceptance criteria:
  - Deliver a review-ready technical SEO audit only; do not change code, markup, or hosting configuration.
  - Test rendered and raw HTML visibility for the calculator instructions, battery models, tenure options, validation messages, scheme results, lead-acid versus lithium comparison, and six lifecycle stages.
  - Check heading order, landmark structure, form labels, accessible names, crawlability of client-rendered states, and whether important explanatory text exists without user interaction.
  - Identify the cause and SEO or usability impact of concatenated or missing whitespace in extracted headings and body copy.
  - Document reproducible evidence, affected URLs or components, recommended fixes, priority, and implementation effort.
  - Require owner approval before any structural, accessibility, or rendering changes are implemented.
- Latest summary: CMO review complete; exact action requires human approval.
- Last updated: 2026-08-04T12:30:46Z
- Updated: 2026-08-04T12:30:46Z


### TASK-004 — Rewrite core-page title tags, meta descriptions, and H1s around India e-rickshaw battery search intent

- ID: TASK-004
- Title: Rewrite core-page title tags, meta descriptions, and H1s around India e-rickshaw battery search intent
- Owner: seo
- Priority: high
- Status: CMO Review
- Start date: 2026-07-24
- Completed date: not completed
- Objective: Align the homepage, How It Works, For Partners, About, and Contact pages with clearer India, EV battery, e-rickshaw, lithium-battery, financing, and lifecycle-intent terms instead of relying mainly on broad titles such as “How It Works,” “For Partners,” and “About.”
- Acceptance criteria:
  - Produce a review-ready metadata and heading map for all crawled pages with one unique title tag, meta description, and H1 per page.
  - Use evidence-supported positioning such as e-rickshaw batteries, lithium batteries, battery financing, battery monitoring, and battery recycling in the relevant pages without keyword stuffing.
  - Keep each page mapped to a distinct primary intent and document proposed character lengths and target keywords.
  - Do not implement any title, meta, or heading changes until the owner approves the exact recommendations.
- Latest summary: CMO review complete; exact action requires human approval.
- Last updated: 2026-08-04T12:30:46Z
- Updated: 2026-08-04T12:30:46Z


### TASK-006 — Create an owner-review landing-page brief for “E-Rickshaw Lithium Battery Price and EMI in India”

- ID: TASK-006
- Title: Create an owner-review landing-page brief for “E-Rickshaw Lithium Battery Price and EMI in India”
- Owner: content
- Priority: high
- Status: CMO Review
- Start date: 2026-07-24
- Completed date: not completed
- Objective: Address high-intent searches for e-rickshaw lithium-battery cost, financing, EMI, battery life, and replacement economics, which are currently handled mainly inside the broader How It Works page and its interactive calculator.
- Acceptance criteria:
  - Deliver a review-ready brief, not a published page or implementation.
  - Define the primary audience, search intent, proposed title, meta description, H1, URL slug, keyword cluster, and page outline.
  - Cover price factors, available voltage and Ah choices shown in the crawl, tenure options, EMI expectations, lifespan, lead-acid comparison, warranty or service considerations, and a contact or WhatsApp next step.
  - Link conceptually to the existing How It Works calculator without duplicating its full functionality.
  - Clearly label all pricing, finance, lifespan, and performance claims that require owner or product-team verification.
  - Make no website, publishing, or external changes without owner approval.
- Latest summary: CMO review complete; exact action requires human approval.
- Last updated: 2026-08-04T12:30:46Z
- Updated: 2026-08-04T12:30:46Z


### TASK-007 — Audit and prioritize Core Web Vitals and page-structure fixes for image-heavy lifecycle and partner pages

- ID: TASK-007
- Title: Audit and prioritize Core Web Vitals and page-structure fixes for image-heavy lifecycle and partner pages
- Owner: seo
- Priority: high
- Status: CMO Review
- Start date: 2026-07-24
- Completed date: not completed
- Objective: Identify technical SEO and performance risks visible in the crawl, including multiple large responsive image requests, six lifecycle-stage images, repeated partner-logo blocks, and potentially inefficient page structures.
- Acceptance criteria:
  - Produce a review-ready audit covering the homepage, How It Works, For Partners, and About pages.
  - Validate image dimensions, loading behavior, compression, responsive sizing, lazy-loading boundaries, and above-the-fold priority using live performance testing before recommending implementation.
  - Investigate the repeated Bajaj Finserv and BatteryPool logo markup shown on For Partners and determine whether it represents intentional repetition or a rendering/content defect.
  - Check heading hierarchy, duplicate navigation structures, excessive DOM or repeated content, and crawlability of interactive sections such as the EMI calculator.
  - Rank fixes by expected SEO or user-impact and implementation effort.
  - Do not alter code, images, markup, or hosting configuration until the owner approves the prioritized fixes.
- Latest summary: CMO review complete; exact action requires human approval.
- Last updated: 2026-08-04T12:30:46Z
- Updated: 2026-08-04T12:30:46Z


### TASK-038 — Audit sitewide structured-data and breadcrumb opportunities for products, articles, organization, and core lifecycle pages

- ID: TASK-038
- Title: Audit sitewide structured-data and breadcrumb opportunities for products, articles, organization, and core lifecycle pages
- Owner: seo
- Priority: medium
- Status: CMO Review
- Start date: 2026-07-28
- Completed date: not completed
- Objective: Improve search-engine understanding and eligible result presentation because the crawl exposes product variants, article dates, breadcrumbs, organization details, and partner claims but provides no confirmed evidence of JSON-LD structured data across the crawled pages.
- Acceptance criteria:
  - Deliver a diagnostic audit and implementation brief only; do not add, remove, or alter structured data, breadcrumbs, metadata, or templates without owner approval.
  - Check the crawl evidence for Organization, WebSite, BreadcrumbList, Product, Article, and applicable FAQ or ContactPage entities across the homepage, Products, Blog, both articles, Contact, How It Works, For Partners, About, and For Investors.
  - Map each recommended entity to a specific URL and identify required fields, including product variant identity, price availability, article date, author, image, and organization contact details.
  - Flag claims that require owner or product-team verification before inclusion, especially product specifications, certifications, warranty, pricing, financial figures, and regulatory statements.
  - Document validation requirements and clearly distinguish confirmed crawl findings from items requiring live source inspection or owner confirmation.
- Latest summary: CMO review complete; exact action requires human approval.
- Last updated: 2026-08-04T12:30:46Z
- Updated: 2026-08-04T12:30:46Z


### TASK-015 — Create an owner-review e-rickshaw battery warranty, service, and replacement-support page

- ID: TASK-015
- Title: Create an owner-review e-rickshaw battery warranty, service, and replacement-support page
- Owner: content
- Priority: medium
- Status: CMO Review
- Start date: 2026-07-24
- Completed date: not completed
- Objective: Address practical post-purchase searches for lithium-battery warranty, service support, failure handling, and replacement while the crawl describes maintenance alerts and service routing but exposes no dedicated support or warranty page.
- Acceptance criteria:
  - Deliver a review-ready brief, not publishable copy or website changes.
  - Define the audience, search intent, proposed title, meta description, H1, URL slug, keyword cluster, and page outline.
  - Cover service-request steps, battery-health diagnosis, maintenance alerts, nearest service-point workflow, replacement or buyback handoff, and driver or dealer contact options.
  - Separate verified iTarang policies from general educational guidance and define an FAQ set for warranty duration, exclusions, turnaround time, and eligibility.
  - Mark every warranty, service-level, replacement, buyback, availability, and geographic-coverage claim for owner or product-team verification.
  - Require owner approval before drafting, publishing, or implementing the page.
- Latest summary: CMO review complete; exact action requires human approval.
- Last updated: 2026-08-04T12:30:46Z
- Updated: 2026-08-04T12:30:46Z


### TASK-037 — Create an owner-review e-rickshaw lithium battery price, EMI, and total-cost landing-page brief

- ID: TASK-037
- Title: Create an owner-review e-rickshaw lithium battery price, EMI, and total-cost landing-page brief
- Owner: content
- Priority: high
- Status: CMO Review
- Start date: 2026-07-28
- Completed date: 2026-08-04
- Objective: Capture transactional Indian search intent that is not clearly served by the current site, where the Products page includes a ₹49,000 lithium comparison figure and the Contact page offers role-based enquiries but no dedicated price, EMI, or ownership-cost resource for e-rickshaw drivers and fleet owners.
- Acceptance criteria:
  - Deliver a research and SEO brief only; do not publish a page, add pricing or finance claims, or modify existing content without owner approval.
  - Define the recommended URL, title tag, meta description, H1, audience, keyword cluster, funnel stage, and conversion path for searches such as e-rickshaw battery price, lithium battery EMI, and lithium versus lead-acid running cost.
  - Separate product pricing, EMI eligibility, financing availability, replacement cost, charging cost, and total-cost claims so the brief does not duplicate the existing informal-financing article or general FAQ decision-support task.
  - Use the crawl's Products comparison table, product variants, Contact role selection, and driver WhatsApp path as evidence, and flag every numerical, financial, warranty, range, lifespan, or availability statement for owner or product-team verification.
  - Recommend review-ready internal-link destinations to Products, Contact, and approved financing resources without implementing the links.
- Latest summary: CMO approved safe review work: Review-ready price, EMI, and total-cost SEO brief saved to `/opt/data/profiles/itarang_cmo/content/TASK-037-e-rickshaw-battery-price-emi-total-cost-landing-page-brief.md`; separates price, eligibility, finance availability, replacement, charging, and TCO claims with owner/product/finance verification gates; no website or external changes made.
- Last updated: 2026-08-04T12:30:46Z
- Updated: 2026-08-04T12:30:46Z
- Change status: revision requested
- CMO review note: v1 auto-completed this task without a human approval gate; artifact retained for cold CMO review.

### TASK-033 — Create an owner-review India e-rickshaw lithium-battery FAQ and decision-support content brief

- ID: TASK-033
- Title: Create an owner-review India e-rickshaw lithium-battery FAQ and decision-support content brief
- Owner: content
- Priority: medium
- Status: CMO Review
- Start date: 2026-07-27
- Completed date: 2026-08-04
- Objective: Address recurring pre-purchase search questions that are not visible in the crawl, while the site currently relies on product claims, a comparison table, a role-based contact form, and two broad industry articles rather than a driver-facing FAQ or decision-support resource.
- Acceptance criteria:
  - Deliver a research and SEO brief only; do not publish an FAQ, add structured data, or modify existing pages without owner approval.
  - Define whether the FAQ should be a standalone resource or an approved section of an existing page, including proposed URL, title tag, meta description, H1, and keyword cluster.
  - Cover questions about lithium versus lead-acid, charging time, expected life, daily use, safety, maintenance, warranty routing, and when to contact a dealer, without duplicating existing warranty, maintenance, compatibility, or Products tasks.
  - Map each proposed question to crawl evidence or clearly label it as search-intent-based and requiring owner verification.
  - Require owner or product-team approval for all numerical, safety, warranty, cost, range, lifespan, and availability claims.
  - Recommend non-implemented links to the approved product, Contact, How It Works, warranty, and service resources.
- Latest summary: CMO approved safe review work: Review-ready FAQ and decision-support brief saved to `/opt/data/profiles/itarang_cmo/content/TASK-033-india-e-rickshaw-lithium-battery-faq-decision-support-brief.md`; recommends a standalone resource, maps 13 owner-verification-gated questions to crawl/search evidence, and records non-implemented internal links; no website or external changes made.
- Last updated: 2026-08-04T12:30:46Z
- Updated: 2026-08-04T12:30:46Z
- Change status: revision requested
- CMO review note: v1 auto-completed this task without a human approval gate; artifact retained for cold CMO review.

### TASK-030 — Create an owner-review India e-rickshaw battery service-area and dealer-support landing-page brief

- ID: TASK-030
- Title: Create an owner-review India e-rickshaw battery service-area and dealer-support landing-page brief
- Owner: content
- Priority: medium
- Status: CMO Review
- Start date: 2026-07-26
- Completed date: 2026-08-04
- Objective: Address local and support-oriented search intent that is currently represented mainly by the Gurugram office address, generic Contact page, and role-based WhatsApp links, with no crawl evidence of dealer, service, city, or availability pages for drivers across India.
- Acceptance criteria:
  - Deliver a research and SEO brief only; do not publish a location page, claim service coverage, or modify the website.
  - Define whether a national service page, verified city pages, dealer-support page, or dealer locator is the safest approved information architecture.
  - Specify the proposed URL, title tag, meta description, H1, audience, search intent, keyword cluster, and outline for verified e-rickshaw battery availability and support searches.
  - Separate genuine service, dealer, installation, warranty, and contact intent so the brief does not duplicate the existing warranty and after-sales task.
  - Require owner verification for every city, dealer, service-point, installation, response-time, coverage, and availability statement.
  - Recommend approved links and conversion paths to Products, Contact, WhatsApp, and warranty resources without implementing or publishing anything.
- Latest summary: CMO approved safe review work: Review-ready service-area and dealer-support brief saved to `/opt/data/profiles/itarang_cmo/content/TASK-030-india-e-rickshaw-battery-service-area-dealer-support-brief.md`; recommends a verified national hub before city pages or a locator and flags all coverage, dealer, installation, availability, and response claims for owner verification; no website or external changes made.
- Last updated: 2026-08-04T12:30:46Z
- Updated: 2026-08-04T12:30:46Z
- Change status: revision requested
- CMO review note: v1 auto-completed this task without a human approval gate; artifact retained for cold CMO review.

### TASK-012 — Audit and remediate the crawl-discovered iTarang 404 URL and broken internal-link paths

- ID: TASK-012
- Title: Audit and remediate the crawl-discovered iTarang 404 URL and broken internal-link paths
- Owner: seo
- Priority: high
- Status: CMO Review
- Start date: 2026-07-24
- Completed date: not completed
- Objective: Protect crawl efficiency and user journeys by identifying which crawled or sitemap-discovered path returned the 404 page and checking for additional broken internal links across the nine sitemap URLs.
- Acceptance criteria:
  - Produce a review-ready broken-link report covering the homepage, product pages, partner pages, investor page, blog hub, and both blog articles.
  - Identify the exact source URL, destination URL, HTTP status, anchor text, and whether each issue is an internal link, sitemap entry, redirect, or intentionally missing page.
  - Recommend a verified destination, redirect, removal, or owner-approved missing-page decision for every confirmed broken path.
  - Check that all sitemap URLs return the intended canonical page rather than a 404, duplicate, or unexpected route.
  - Do not change redirects, sitemap entries, links, or pages without owner approval.
- Latest summary: Push status: not pushed. GitHub rejected authentication with `could not read Username for 'https://github.com'`. Production was not published or merged.
- Last updated: 2026-07-27T09:22:52+00:00
- Report: content/TASK-012-broken-link-audit.md
- Human decision: approve
- Human decision by: cmo-admin
- Human decision at: 2026-07-27T08:00:35+00:00
- Human decision comment: Approved without comment.


### TASK-020 — Create an owner-review India e-rickshaw battery maintenance-alert and troubleshooting FAQ resource

- ID: TASK-020
- Title: Create an owner-review India e-rickshaw battery maintenance-alert and troubleshooting FAQ resource
- Owner: content
- Priority: medium
- Status: CMO Review
- Start date: 2026-07-24
- Completed date: not completed
- Objective: Address driver and dealer searches for diagnosing battery-health warnings, abnormal charging, temperature issues, deep discharge, and service escalation using the monitoring capabilities already described on the site.
- Acceptance criteria:
  - Deliver a review-ready content brief rather than publishable copy or website changes, including proposed URL, title, meta description, H1, intent map, keyword cluster, and outline.
  - Use crawl evidence covering SOH, SOC, temperature, charge cycles, anomaly alerts, deep-discharge patterns, abnormal charging, and routing to the nearest service point.
  - Separate basic driver checks, dealer checks, and cases requiring iTarang or service-team support so the resource does not duplicate the warranty and replacement-support page task.
  - Define an FAQ set covering warning interpretation, charging interruptions, temperature alerts, reduced range, data visibility, and escalation steps without inventing diagnostic thresholds.
  - Mark all technical, safety, service-level, warranty, and geographic-coverage claims for owner or engineering verification and require approval before drafting or publishing.
- Latest summary: • `/opt/data/profiles/itarang_cmo/tasks.md` — [patch] Patch validation failed (no files were modified): • `/opt/data/profiles/itarang_cmo/tasks.md`: hunk (no hint) not found — Found 7 matches for old_string. Provide more context to mak…
- Last updated: 2026-07-27T08:22:43+00:00
- Human decision: approve
- Human decision by: cmo-admin
- Human decision at: 2026-07-27T08:00:39+00:00
- Human decision comment: Approved without comment.


### TASK-016 — Build an India e-rickshaw battery search-content gap plan beyond financing and battery-passport topics

- ID: TASK-016
- Title: Build an India e-rickshaw battery search-content gap plan beyond financing and battery-passport topics
- Owner: content
- Priority: medium
- Status: CMO Review
- Start date: 2026-07-24
- Completed date: not completed
- Objective: Expand the two-article blog from investor and ecosystem thought leadership into driver- and dealer-facing informational coverage around everyday lithium-battery ownership decisions that are only briefly mentioned in the crawl.
- Acceptance criteria:
  - Deliver a prioritized editorial gap map with no more than six distinct article or FAQ opportunities and a defined primary intent for each.
  - Prioritize non-duplicate topics such as battery charging practices, range expectations, operating-cost comparison, battery safety, and end-of-life decisions only where they do not duplicate the existing financing, voltage-selection, price-and-EMI, or recycling backlog tasks.
  - For each opportunity, provide a proposed title, URL slug, audience, keyword cluster, outline, conversion goal, and recommended internal links.
  - Map each topic to a specific gap in the crawl: only two blog articles, no driver-facing practical guide, no standalone charging or safety resource, and lifecycle claims concentrated on commercial pages.
  - List all technical, financial, safety, environmental, and performance claims requiring owner or engineering verification.
  - Keep the deliverable research and briefing only; require owner approval before drafting or publishing.
- Latest summary: Reason: the approved TASK-016 deliverable is explicitly “research and editorial briefing only”; it prohibits drafting, website changes, and publication until a separate owner approval. The dashboard comment provides no article, URL, or exact implementation scope. The local `cmo-changes` branch already contains an unrelated prior commit (`a7ae61c`), and no remote `cmo-changes` branch exists, so I did not push it or alter it.
- Last updated: 2026-07-27T08:22:43+00:00
- Human decision: approve
- Human decision by: cmo-admin
- Human decision at: 2026-07-27T08:00:32+00:00
- Human decision comment: Approved without comment.


### TASK-014 — Create an owner-review e-rickshaw lithium battery model and specification comparison hub

- ID: TASK-014
- Title: Create an owner-review e-rickshaw lithium battery model and specification comparison hub
- Owner: content
- Priority: high
- Status: CMO Review
- Start date: 2026-07-24
- Completed date: not completed
- Objective: Capture model- and specification-oriented searches using the calculator's visible 51.2V, 60.8V, 64V, and 73.6V battery options while giving users a crawlable alternative to selecting models inside an interactive form.
- Acceptance criteria:
  - Deliver a review-ready content and SEO brief only, with proposed URL, title, meta description, H1, keyword cluster, and page outline.
  - Organize the calculator-listed models by voltage, Ah capacity, intended use, compatibility considerations, and available financing pathway without inventing specifications.
  - Define a comparison table or faceted structure that avoids thin duplicate pages and specifies which combinations should remain non-indexable.
  - Link conceptually to the existing How It Works calculator, relevant lifecycle explanations, and Contact or WhatsApp conversion paths.
  - Identify all model, range, cycle-life, compatibility, price, warranty, and availability claims requiring owner or engineering verification.
  - Require owner approval before any product content or page is published.
- Latest summary: No publish or merge was performed. The local `cmo-changes` branch contains the commit; unrelated pre-existing `cmo-dashboard/` files remain untracked and were not included.
- Last updated: 2026-07-27T08:22:43+00:00
- Human decision: approve
- Human decision by: cmo-admin
- Human decision at: 2026-07-27T08:00:45+00:00
- Human decision comment: Approved without comment.


### TASK-013 — Create an indexable India e-rickshaw battery solution structure for Drivers, Dealers, and OEMs

- ID: TASK-013
- Title: Create an indexable India e-rickshaw battery solution structure for Drivers, Dealers, and OEMs
- Owner: seo
- Priority: high
- Status: CMO Review
- Start date: 2026-07-24
- Completed date: not completed
- Objective: Convert the homepage audience blocks and the For Partners page's tabbed NBFC, dealer, OEM, and customer content into a search-visible structure for distinct commercial intents that are not represented as dedicated sitemap pages.
- Acceptance criteria:
  - Deliver an owner-review information-architecture recommendation identifying whether separate pages, server-rendered sections, or a consolidated page best fits each audience.
  - Define unique URL, title tag, meta description, H1, primary intent, and heading outline for driver, dealer, and OEM journeys.
  - Specify indexability, canonical, navigation, and internal-link requirements so tabbed or client-rendered content is not hidden from search engines.
  - Include distinct conversion paths for battery purchase or financing, dealer partnership, and OEM lifecycle or EPR requirements.
  - Flag every financing, product capability, partner, compliance, and performance claim requiring owner verification.
  - Do not create pages, modify tabs, or change navigation without owner approval.
- Latest summary: The original build-lock issue is resolved; the subsequent serial `npm run build` completed successfully.
- Last updated: 2026-07-27T08:22:43+00:00
- Human decision: approve
- Human decision by: cmo-admin
- Human decision at: 2026-07-27T08:00:21+00:00
- Human decision comment: Approved without comment.


### TASK-010 — Design an India city-level e-rickshaw battery financing landing-page template for calculator-supported locations

- ID: TASK-010
- Title: Design an India city-level e-rickshaw battery financing landing-page template for calculator-supported locations
- Owner: seo
- Priority: high
- Status: CMO Review
- Start date: 2026-07-24
- Completed date: not completed
- Objective: Capture location-qualified searches for e-rickshaw battery EMI and lithium-battery financing by using the calculator's listed cities and Pan-India option, while the sitemap currently exposes no city-specific pages.
- Acceptance criteria:
  - Produce a review-ready SEO and content template, not published pages or implementation.
  - Prioritize a small test set of cities from the crawl's calculator list and document the evidence-based selection criteria.
  - Define one distinct search intent, URL pattern, title, meta description, H1, supporting headings, and local keyword set for the template.
  - Specify unique content requirements covering eligible audience, available battery-voltage and Ah choices, financing workflow, city availability, WhatsApp or contact conversion, and links to the existing calculator and How It Works page.
  - Prevent thin or duplicated location pages by defining minimum unique local information and clear noindex or consolidation rules where city-level evidence is insufficient.
  - Flag all city coverage, financing availability, EMI, lender, pricing, and product claims for owner verification and require approval before creation.
- Latest summary: TASK-010 moved to CMO Review with the review-ready five-city SEO/content template saved at `/opt/data/profiles/itarang_cmo/content/TASK-010-india-city-e-rickshaw-battery-financing-template.md`; no pages or external changes were made.
- Last updated: 2026-07-27T08:22:43+00:00


### TASK-009 — Create an owner-review India e-rickshaw battery recycling and buyback search landing page

- ID: TASK-009
- Title: Create an owner-review India e-rickshaw battery recycling and buyback search landing page
- Owner: content
- Priority: high
- Status: CMO Review
- Start date: 2026-07-24
- Completed date: not completed
- Objective: Address distinct search intent around e-rickshaw battery recycling, lithium-battery buyback, battery end-of-life value, and responsible disposal, which the crawl presents only as one stage of the broader lifecycle and as a regulatory topic in the Battery Passport article.
- Acceptance criteria:
  - Deliver a review-ready content brief only; do not publish or modify the website.
  - Define the audience, primary search intent, proposed title, meta description, H1, URL slug, keyword cluster, and page outline.
  - Cover how iTarang's buyback process uses state-of-health data, what happens at end-of-first-life, lithium-battery recycling, EPR relevance in India, and a driver, dealer, OEM, or recycler contact pathway.
  - Separate driver-facing, dealer-facing, OEM-facing, and recycler-facing questions so the page does not duplicate the existing investor-focused Battery Passport article.
  - Identify every recycling, recovery-rate, buyback-value, compliance, and environmental claim requiring owner or product-team verification.
  - Require owner approval before research is converted into publishable content or implemented.
- Latest summary: TASK-009 brief saved to `/opt/data/profiles/itarang_cmo/content/TASK-009-e-rickshaw-battery-recycling-buyback-brief.md`, `tasks.md` moved to CMO Review, and no website or external changes were made.
- Last updated: 2026-07-27T08:22:43+00:00


### TASK-028 — Research an owner-review India e-rickshaw lithium battery charging, range, and operating-cost content hub

- ID: TASK-028
- Title: Research an owner-review India e-rickshaw lithium battery charging, range, and operating-cost content hub
- Owner: content
- Priority: medium
- Status: CMO Review
- Start date: 2026-07-26
- Completed date: not completed
- Objective: Address practical driver and fleet-owner search intent that is only scattered across the Products and How It Works crawl content, including charging time, range per charge, battery usage, operating economics, and the lead-acid comparison.
- Acceptance criteria:
  - Deliver a research and SEO brief only; do not publish content or modify the website.
  - Define a proposed hub URL, title tag, meta description, H1, audience segments, search intent, keyword cluster, and non-overlapping article or section structure.
  - Cover charging practices, expected range factors, daily operating patterns, downtime, electricity-cost considerations, battery sizing context, and total operating-cost questions without duplicating the existing price-and-EMI, compatibility, maintenance, warranty, or recycling tasks.
  - Use the crawl's existing evidence such as 3–4 hour charging, 80–120 km range, LiFePO4 chemistry, and lead-acid comparison only as claims to verify, not as independently validated facts.
  - Flag all range, charging, lifespan, savings, safety, and performance statements for owner or product-team approval.
  - Recommend contextual links to the approved Products, How It Works, warranty, and contact destinations without implementing them.
- Latest summary: Review-ready brief saved to `/opt/data/profiles/itarang_cmo/content/TASK-028-india-e-rickshaw-battery-charging-range-operating-cost-hub-brief.md`; crawl figures and all range, charging, chemistry, safety, lifespan, savings, performance, and cost claims remain marked for owner/product verification; no website or external changes made.
- Last updated: 2026-07-26


### TASK-031 — Create an owner-review e-rickshaw lithium-battery buying and compatibility guide

- ID: TASK-031
- Title: Create an owner-review e-rickshaw lithium-battery buying and compatibility guide
- Owner: content
- Priority: high
- Status: CMO Review
- Start date: 2026-07-27
- Completed date: not completed
- Objective: Capture driver and fleet-owner searches for e-rickshaw lithium-battery selection because the crawl exposes 11 voltage-and-capacity combinations through a selector but provides no crawlable buying guide explaining vehicle compatibility, capacity selection, charging requirements, or fitment questions.
- Acceptance criteria:
  - Deliver a research and SEO brief only; do not publish content or modify the website without owner approval.
  - Define the proposed URL, title tag, meta description, H1, target audience, search intent, keyword cluster, and outline.
  - Cover voltage, Ah, kWh, vehicle compatibility, range expectations, charger compatibility, installation questions, and driver/dealer decision criteria using only owner-verified product information.
  - Separate informational battery-selection intent from the existing Products technical audit, warranty/service brief, and financing content.
  - Flag every compatibility, range, charging, fitment, price, and performance statement for owner or product-team verification.
  - Recommend approved internal links to Products, Contact, How It Works, and relevant lifecycle resources without implementing them.
- Latest summary: Review-ready buying and compatibility SEO brief saved to `/opt/data/profiles/itarang_cmo/content/TASK-031-e-rickshaw-lithium-battery-buying-compatibility-guide.md`; all product and performance claims require owner/product verification and no website or external changes were made.
- Last updated: 2026-07-27


### TASK-022 — Create an owner-review e-rickshaw lithium battery product and model comparison page

- ID: TASK-022
- Title: Create an owner-review e-rickshaw lithium battery product and model comparison page
- Owner: content
- Priority: high
- Status: CMO Review
- Start date: 2026-07-25
- Completed date: not completed
- Objective: Capture commercial searches for e-rickshaw lithium batteries and provide a crawlable product destination because the navigation exposes Products without a linked product page, the sitemap contains no product URL, and the crawl exposes battery selection only inside the interactive How It Works calculator.
- Acceptance criteria:
  - Deliver a review-ready SEO and content brief only; do not publish or modify the website.
  - Define the proposed URL, title tag, meta description, H1, primary search intent, keyword cluster, and audience.
  - Specify a crawlable comparison structure for the battery models and voltage or Ah options available in the product system, subject to owner and product-team verification.
  - Cover intended vehicle use, compatibility inputs, lifecycle monitoring, financing pathway, warranty or service information, and contact or WhatsApp conversion without duplicating the separate price-and-EMI or selection guides.
  - Identify all model, voltage, capacity, pricing, range, warranty, lifespan, and availability claims requiring owner approval.
  - Define internal links to How It Works, the EMI calculator, Contact, and relevant supporting content.
- Latest summary: Review-ready product/model comparison brief saved to `/opt/data/profiles/itarang_cmo/content/TASK-022-e-rickshaw-lithium-battery-product-model-comparison-page-brief.md`; owner approval required for product data and claims; no website or external changes made.
- Last updated: 2026-07-25


### TASK-005 — Build an internal-link map connecting e-rickshaw battery content to How It Works, EMI calculator, Contact, and partner conversion pages

- ID: TASK-005
- Title: Build an internal-link map connecting e-rickshaw battery content to How It Works, EMI calculator, Contact, and partner conversion pages
- Owner: seo
- Priority: high
- Status: CMO Review
- Start date: 2026-07-24
- Completed date: not completed
- Objective: Strengthen topical relevance and conversion paths by adding contextual links between the blog, homepage, lifecycle explanation, financing calculator, contact form, and audience-specific partner sections.
- Acceptance criteria:
  - Audit current contextual links beyond the repeated global navigation and identify orphaned or weakly connected commercial intents.
  - Specify source URL, destination URL, recommended anchor text, and placement for every proposed link.
  - Prioritize links from both crawled blog articles to the relevant lifecycle, financing, recycling, and contact destinations.
  - Include links from the How It Works financing and lead-acid-versus-lithium sections to the appropriate conversion destination.
  - Submit the link plan for owner approval before any website changes.
- Latest summary: Review-ready internal-link map saved to `/opt/data/profiles/itarang_cmo/content/TASK-005-internal-link-map-e-rickshaw-battery-conversion-paths.md`; audited contextual-link gaps and proposed source, destination, anchor, and placement rows for both crawled articles, lifecycle/financing/comparison sections, homepage, product, partner, recycling, and contact paths; no website or external changes made.
- Last updated: 2026-07-24T14:18:50+00:00


### TASK-008 — Create an owner-review content brief for choosing e-rickshaw battery voltage, Ah capacity, charging, and maintenance

- ID: TASK-008
- Title: Create an owner-review content brief for choosing e-rickshaw battery voltage, Ah capacity, charging, and maintenance
- Owner: content
- Priority: medium
- Status: CMO Review
- Start date: 2026-07-24
- Completed date: not completed
- Objective: Fill practical informational gaps for Indian drivers and dealers: the crawl lists many 51.2V, 60.8V, 64V, and 73.6V battery models but does not provide a standalone explanation of selection, compatibility, charging, or maintenance.
- Acceptance criteria:
  - Deliver a review-ready content brief only; do not draft, publish, or modify the website.
  - Target distinct search intents such as which lithium battery is suitable for an e-rickshaw, how to choose voltage and Ah, battery range, charging practices, and maintenance.
  - Include a proposed title, meta description, H1, URL slug, keyword cluster, audience, article outline, FAQ opportunities, and internal-link recommendations.
  - Explain how vehicle usage, payload, route conditions, charging access, and compatibility affect selection without making unsupported product claims.
  - Identify all technical, safety, warranty, and compatibility statements requiring owner or engineering verification.
  - Require owner approval before research is converted into publishable content or implemented on the site.
- Latest summary: Review-ready voltage, Ah, range, charging, maintenance, compatibility, FAQ, and internal-link brief saved to `/opt/data/profiles/itarang_cmo/content/TASK-008-e-rickshaw-battery-voltage-ah-charging-maintenance-brief.md`; owner approval required before drafting or implementation; no website or external changes made.
- Last updated: 2026-07-24T13:18:11+00:00


### TASK-019 — Create an owner-review e-rickshaw lithium battery compatibility and installation guide

- ID: TASK-019
- Title: Create an owner-review e-rickshaw lithium battery compatibility and installation guide
- Owner: content
- Priority: high
- Status: CMO Review
- Start date: 2026-07-24
- Completed date: not completed
- Objective: Capture practical pre-purchase searches from e-rickshaw drivers and dealers who need to determine battery fit, installation requirements, IoT setup, and activation workflow before choosing a lithium battery.
- Acceptance criteria:
  - Deliver a research and SEO brief only with proposed URL, title tag, meta description, H1, keyword cluster, audience, and heading outline.
  - Base the outline on crawl evidence that the site describes dealer installation, battery and IoT-device pairing, 24-hour activation, battery models, and city selection but provides no dedicated compatibility or installation resource.
  - Cover vehicle compatibility inputs, voltage and model selection, physical installation, IoT pairing, activation, safety checks, and when to contact a dealer, while avoiding unverified technical specifications.
  - Define contextual internal links to How It Works, the EMI calculator, For Partners, Contact, and relevant future model content without duplicating the existing price, financing, warranty, recycling, or general lifecycle tasks.
  - Flag all compatibility, installation-time, safety, warranty, availability, and performance claims for owner or product-team verification and require approval before publication.
- Latest summary: - Full `npm run lint` still reports 7 pre-existing errors in unrelated files. No unrelated files were changed.
- Last updated: 2026-07-24T08:16:02+00:00
- Human decision: approve
- Human decision by: cmo-admin
- Human decision at: 2026-07-24T06:13:08+00:00
- Human decision comment: Approved without comment.


### TASK-018 — Audit canonical, robots, indexability, and structured-data coverage for iTarang sitemap and footer-linked URLs

- ID: TASK-018
- Title: Audit canonical, robots, indexability, and structured-data coverage for iTarang sitemap and footer-linked URLs
- Owner: seo
- Priority: high
- Status: CMO Review
- Start date: 2026-07-24
- Completed date: not completed
- Objective: Verify that important commercial, blog, legal, and conversion URLs are eligible for correct indexing and are represented consistently beyond the nine URLs shown in the crawl sitemap.
- Acceptance criteria:
  - Audit canonical tags, robots directives, HTTP status, sitemap inclusion, Open Graph metadata, and relevant Organization, WebSite, BreadcrumbList, Article, and FAQ structured-data opportunities for every crawled URL.
  - Check the footer-linked Privacy Policy and Terms of Service URLs because they appear in page content but are absent from the supplied sitemap listing.
  - Identify duplicate, missing, conflicting, or incomplete indexability signals and distinguish required fixes from optional enhancements.
  - Provide a URL-by-URL implementation specification and validation checklist without changing sitemap, metadata, canonicals, robots directives, or schema.
  - Require owner approval before any technical SEO changes are implemented.
- Latest summary: TASK-018 is in CMO Review with the live audit and owner-approval implementation specification saved to `/opt/data/profiles/itarang_cmo/content/TASK-018-canonical-robots-indexability-schema-audit.md`; `tasks.md` was updated without making website or SEO changes.
- Last updated: 2026-07-24T08:16:02+00:00

## Human Approval

### TASK-068 — Add concurrency guard before review runs

- ID: TASK-068
- Title: Add concurrency guard before review runs
- Owner: ops
- Priority: unassigned (not present in v2 record)
- Status: Human Approval
- Start date: 2026-08-04
- Completed date: not completed
- Objective: Before Item 5, protect read-modify-write task updates with a lock file or compare-and-swap so overlapping execute and review runs cannot silently lose an update.
- Acceptance criteria:
  - Concurrency verification completes with zero silently lost task updates.
- Latest summary: CMO review complete; exact action requires human approval.
- Last updated: 2026-08-04T10:09:24Z
- Skill: ops
- Description: Before Item 5, protect read-modify-write task updates with a lock file or compare-and-swap so overlapping execute and review runs cannot silently lose an update.
- Attachment: /opt/data/profiles/itarang_cmo/ops/TASK-068-concurrency-guard-review-brief.md
- Metric: Concurrency verification completes with zero silently lost task updates.
- Tag: action to be taken by: cmo
- Updated: 2026-08-04T10:09:24Z
- Change status: commissioning

### TASK-017 — Audit and improve iTarang Core Web Vitals from oversized images, repeated assets, and client-rendered sections

- ID: TASK-017
- Title: Audit and improve iTarang Core Web Vitals from oversized images, repeated assets, and client-rendered sections
- Owner: seo
- Priority: high
- Status: Human Approval
- Start date: 2026-07-24
- Completed date: not completed
- Acceptance criteria:
  - Produce a review-ready performance audit covering image dimensions, lazy-loading behavior, duplicate logo and partner-logo requests, JavaScript-rendered content, and above-the-fold resource loading.
  - Use crawl evidence such as repeated partner logos, multiple 3840px Next image variants, and interactive calculator, tab, slider, and carousel components to identify likely performance risks.
  - Document affected URL, evidence, likely Core Web Vitals impact, recommended remediation, implementation effort, and validation method for each issue.
  - Prioritize fixes that preserve crawlable text, calculator functionality, accessibility, and conversion paths.
  - Do not optimize assets, change loading behavior, or modify code without owner approval.
- Decision summary:
  - Homepage and lifecycle-page below-the-fold images will use bounded responsive sizes and lazy loading, reducing mobile bytes before the first interaction.
  - Duplicate partner-logo and logo assets will render once instead of issuing repeated image requests, reducing network and DOM work.
  - Client-rendered calculator, tabs, sliders, and carousel sections will keep their visible text and interaction behavior while non-critical work is deferred.
  - Validation will compare mobile Core Web Vitals, image requests, DOM content, accessibility, and conversion paths before and after the change.
- Change list: Bound responsive image sizes; lazy-load below-fold imagery; remove duplicate logo/partner-logo rendering; defer non-critical client-rendered work; validate on mobile and desktop.
- Affected pages: https://itarang.com/ https://itarang.com/how-it-works https://itarang.com/for-partners
- Declared metric: Mobile Core Web Vitals / page weight / image requests
- Measurement method: Lighthouse performance and SEO categories using Chromium 151 mobile defaults; one raw JSON report per page and phase retained in /opt/data/profiles/itarang_cmo/state/website-metrics/TASK-017/.
- Diff summary: Bound responsive image sizes and lazy-loaded below-fold imagery; removed duplicate logo/partner-logo rendering; deferred non-critical client-rendered work.
- Commit hash(es): ff030f77b3df3f7f81b683206ff3a8366683e827
- Branch: cmo-changes
- Branch URL: https://github.com/iTarangIT/website/tree/cmo-changes
- Commit URL: https://github.com/iTarangIT/website/commit/ff030f77b3df3f7f81b683206ff3a8366683e827
- Preview URL: https://itarangwebsite.vercel.app
- Live URL: https://itarang.com
- Metrics evidence: /opt/data/profiles/itarang_cmo/state/website-metrics/TASK-017 (6 raw runs stored)
- Metrics summary: Before is live main; Preview is cmo-changes; After remains awaiting merge.
- Metrics table: | Metric | Before | Preview | After | Change |
  | Performance score · / | 43 | 61 | awaiting merge | +18 |
  | Page weight · / | 619195 bytes | 437574 bytes | awaiting merge | -181621 bytes |
  | Image requests · / | 6 | 1 | awaiting merge | -5 |
  | LCP · / | 5381 ms | 3452 ms | awaiting merge | -1928 ms |
  | Performance score · /how-it-works | 32 | 30 | awaiting merge | -2 |
  | Page weight · /how-it-works | 4546263 bytes | 4815075 bytes | awaiting merge | +268812 bytes |
  | Image requests · /how-it-works | 9 | 8 | awaiting merge | -1 |
  | LCP · /how-it-works | 20399 ms | 17336 ms | awaiting merge | -3063 ms |
  | Performance score · /for-partners | 59 | 66 | awaiting merge | +7 |
  | Page weight · /for-partners | 481070 bytes | 465085 bytes | awaiting merge | -15985 bytes |
  | Image requests · /for-partners | 5 | 4 | awaiting merge | -1 |
  | LCP · /for-partners | 3350 ms | 2655 ms | awaiting merge | -695 ms |
- Risk/cost: Reversible by reverting the branch commit; incorrect loading changes could delay or hide visible content, break interaction, or reduce conversion. No spend or external publishing.
- Risk cost: Reversible by reverting the branch commit; incorrect loading changes could delay or hide visible content, break interaction, or reduce conversion. No spend or external publishing.
- Objective: Identify page-speed and rendering opportunities affecting search visibility and user conversion across the homepage, How It Works, For Partners, Blog, and Contact pages.
- Latest summary: Preview commit and Lighthouse evidence are attached; awaiting human Gate 2 merge to main.
- Change status: awaiting Gate 2
- Last updated: 2026-08-04T09:32:39+00:00
- Human decision: approve
- Human decision by: cmo-admin
- Human decision at: 2026-07-30T11:31:45+00:00
- Human decision comment: Approved without comment.

## Completed

### TASK-002 — Dummy tmux content-agent dispatch

- ID: TASK-002
- Title: Dummy tmux content-agent dispatch
- Owner: content
- Priority: low
- Status: Completed
- Decision summary:
  - A harmless prompt was sent to the persistent cmo-content tmux session.
  - The content agent returned a concise dispatch-validation summary to itarang_cmo.
  - No website, external API, publishing, or spending action occurred.
- Change list: Validate tmux dispatch, summary return, and board update only.
- Diff summary: No repository files changed.
- Commit hash(es): none — no code change
- Branch: not applicable
- Commit URL: not applicable
- Risk/cost: No external impact; fully reversible by removing the test card; no spend.
- Start date: 2026-07-21
- Completed date: 2026-07-24
- Objective: Validate dispatching a harmless task into the persistent cmo-content tmux session and receiving only a concise summary.
- Acceptance criteria:
  - Return a concise summary to itarang_cmo.
  - Update this task card with the latest summary and move it to CMO Review.
  - Make no external API calls, integrations, website changes, or publishing actions.
- Latest summary: CMO approved safe review work: The tmux dispatch path was validated.
- Last updated: 2026-07-24T05:31:18+00:00


### TASK-003 — Create a blog brief: “How to Get More Customers from Google Maps”

- ID: TASK-003
- Title: Create a blog brief: “How to Get More Customers from Google Maps”
- Owner: content
- Priority: high
- Status: Completed
- Decision summary:
  - A review-ready Google Maps article brief was created for busy small-business owners.
  - The brief defines search intent, keywords, an actionable outline, and an Itarang contact CTA.
  - Nothing was published, deployed, or sent to an external service.
- Change list: Create and review the brief only.
- Diff summary: No repository files changed; content brief only.
- Commit hash(es): none — no code change
- Branch: not applicable
- Commit URL: not applicable
- Risk/cost: No external impact; draft can be discarded or revised; no spend.
- Start date: 2026-07-21
- Completed date: 2026-07-24
- Objective: Create a review-ready blog brief to help Itarang attract more local small-business clients through Google Maps and local search.
- Acceptance criteria:
  - Target audience is busy small-business owners.
  - Include search intent, suggested keywords, and a practical article outline.
  - Include a call to action for contacting Itarang.
  - Create a brief, not a 1,500–2,000-word article.
  - Do not publish anything, change the website, or make external changes.
  - Update this task card with the latest concise summary and move it to CMO Review.
- Latest summary: CMO approved safe review work: Review-ready Google Maps blog brief completed with audience, search intent, keyword set, practical outline, Itarang CTA, and drafting safeguards; no publication or external changes made.
- Last updated: 2026-07-24T05:31:18+00:00


### TASK-001 — Draft a dummy blog brief for end-to-end validation

- ID: TASK-001
- Title: Draft a dummy blog brief for end-to-end validation
- Owner: content
- Priority: low
- Status: Completed
- Decision summary:
  - A harmless sample blog brief was created with a proposed title, audience, and three-point outline.
  - The card exercised dispatch, concise summary return, CMO review, and completion handling.
  - No integrations, external API calls, website edits, publishing, or spend occurred.
- Change list: Create the validation brief and record its summary only.
- Diff summary: No repository files changed; local markdown task artifact only.
- Commit hash(es): none — no code change
- Branch: not applicable
- Commit URL: not applicable
- Risk/cost: No external impact; artifact can be deleted or revised; no spend.
- Acceptance criteria:
  - Return a concise summary to itarang_cmo.
  - Make no external API calls or website changes.
  - Include a proposed title, audience, and three-point outline.
- Latest summary: Content agent returned title “A Beginner’s Guide to Building Better Daily Habits”; audience is adults wanting a practical introduction to habit formation; outline covers consistent habits, choosing/reminding, and tracking/recovery. No integrations used. CMO review passed; owner confirmed completion in Discord. No integrations used.\n\n## Backlog\n\n_No tasks._\n\n\n## In Progress\n\n_No tasks._\n\n\n## CMO Review\n\n_No tasks._\n\n\n## Human Approval\n\n_No tasks._\n\n\n## Completed\n\n_No tasks._\n

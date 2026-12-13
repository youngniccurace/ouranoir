# SEO & Content Audit

No ranking, traffic or Search Console data was available; nothing here claims a page ranks for anything. Section 1–4 = **observed implementation**. Section 5–6 = **recommended opportunities** (clearly separated).

## 1. Technical implementation (observed)

| Item | State |
|---|---|
| Titles & meta descriptions | Unique per page (from `PAGES` in `tools/build_pages.py`) |
| Canonical, Open Graph, Twitter cards | Present on every page, but all use the placeholder domain `https://www.example.com` |
| Sitemap / robots | `sitemap.xml` (11 pages + `apply/`), `robots.txt` blocks `/private/`, `/tools/`, `/fan-form-flow/`, `/scss/`, handlers. Sitemap URL is the placeholder domain |
| noindex | `brand.html`, `404.html` |
| Structured data | **Organization** JSON-LD on the homepage only (name, url, logo, email placeholder, description, empty `sameAs`). No FAQPage, Service, BreadcrumbList or WebSite schema |
| Headings | One H1 per page; hierarchy is logical (H1 → H2 → H3) on all pages |
| Language / locale | `lang="en"`, `og:locale` `en_GB`; mixed UK/US spelling |
| Images | WebP with `srcset`, width/height, descriptive alt text; all stock |
| Performance / accessibility | Last measured during development: Lighthouse performance 97; accessibility, best practices, SEO 100; axe clean (light & dark) |
| URLs | `.html` URLs; `service.html` singular while the nav and content say "Services" |

## 2. Titles, descriptions and search intent (observed)

| Page | Title | Meta description (abridged) | Apparent primary keyword | Intent |
|---|---|---|---|---|
| Home | OuraNoir \| Creator Management Agency for OnlyFans Creators & Agencies | Creator-founded OnlyFans management with a 70+ person in-house team: strategy, 24/7 chatting, marketing and traffic. Written contracts, you own your account. | OnlyFans management / creator management agency | Commercial |
| Creators | OnlyFans Creator Management \| Grow Your Page \| OuraNoir | Management for OnlyFans creators: revenue optimization, marketing, 24/7 fan engagement and privacy protection… Apply in 5 minutes. | OnlyFans creator management | Commercial |
| Services | Services \| Account Management, Growth & Fan Engagement \| OuraNoir | Account management, content strategy, 24/7 fan engagement, social media growth, promotion, branding, leak protection and reporting… | OnlyFans account management | Commercial / informational |
| About | About OuraNoir \| A Creator-First Management Team | …creator-first OnlyFans management agency built on ownership, privacy, transparency… | brand | Navigational |
| Agencies | Services For OnlyFans Agencies \| Chatters, Traffic & Operations \| OuraNoir | …24/7 chatting teams, traffic specialists, back-office operations and white-label support | OnlyFans chatting agency / white-label chatters | Commercial (B2B) |
| Careers | Careers \| Remote Chatter & Traffic Specialist Jobs \| OuraNoir | Join OuraNoir's remote team as a chatter, traffic specialist… 18+. | OnlyFans chatter jobs / remote chatter jobs | Transactional (jobs) |
| Partnerships | Partnerships \| Brands, Platforms & Promoters \| OuraNoir | …brand collaborations, creator tools, traffic sources, studios and agency referrals | — | Navigational |
| Investors | Investors \| OuraNoir Creator Management | …diversified creator management business… | — | Navigational |
| Contact | Contact OuraNoir \| Confidential Enquiries | …reply within 2-3 business days | brand | Navigational |
| Apply | Apply to Join OuraNoir \| Creator Application (18+) | …creator-first OnlyFans management agency. Confidential, 18+ only… | OnlyFans agency application | Transactional |
| Privacy / Terms | Privacy Policy \| OuraNoir / Terms & Conditions \| OuraNoir | — | — | Legal |

Keyword terms explicitly present in copy: OnlyFans, creator management, management agency, 24/7, chatting/chatters, fan engagement, traffic, white-label, leak protection/monitoring, takedown, Instagram, TikTok, X, Reddit, remote jobs. Terms common in the category but **absent**: "OnlyFans agency" as an exact phrase in headings, "OFM", "OnlyFans marketing agency", "OnlyFans chatting agency" (only in title), "DMCA", "faceless OnlyFans", "OnlyFans for beginners", "Fansly", location terms.

## 3. Internal linking (observed)

- Body copy links almost exclusively to `apply/` (creators, services, about) or to the page's own `#enquiry` anchor (B2B pages). Home's "Not a creator?" strip is the only body-level link to B2B pages.
- Creators ↔ Services ↔ About do not link to each other in body copy; navigation and footer carry all cross-linking.
- Footer links `creators.html#faq` and `creators.html#process` (the nav's "How It Works" also points to the creators page, not the homepage process).
- Agencies page does not link to services or careers; careers page does not link to agencies.

## 4. Content overlap & cannibalisation (observed)

| Overlap | Pages | Risk |
|---|---|---|
| Creator management pitch (services list, process, eligibility, promise, CTA) | Home, Creators, Services | **High.** Three pages target the same intent ("OnlyFans creator management") with duplicated blocks: "The OuraNoir Creator Promise" (home + creators, identical), "Is OuraNoir Right For You?" (creators + services, identical), creator CTA (3 pages) |
| Service names | Creators (8 cards) vs Services (8 sections) | Same eight services, different depth |
| Process | Home, Creators, Services | Three different versions of a 4-step process |
| Agency services | Agencies vs Partnerships "Agencies" card | Low |

Thin pages: Contact (~160 words), Investors (~325), Partnerships (~328).

## 5. Content gaps (recommended opportunities, not implemented)

Informed by the competitor review of nine OnlyFans agency sites (November 2026), where the strongest sites run 15–30 indexable pages.

1. **FAQ depth + FAQPage schema.** Currently 6 Qs on Creators, none on agencies/careers; the commission answer is incomplete.
2. **Dedicated service pages:** OnlyFans chatting/fan engagement, OnlyFans marketing & traffic, account management, leak protection/DMCA. Currently none exist.
3. **B2B white-label pages:** white-label chatters, OnlyFans chatting agency for agencies.
4. **Situation pages:** beginners / new creators, creators switching agencies (matches the founder story), faceless creators *(only if the owner confirms they accept them)*.
5. **Trust page:** "How we work" / "Is OuraNoir legit?" (contract terms, ownership, payouts, data handling).
6. **Proof:** case studies / results page (needs real, permissioned data: F-91).
7. **Guides / learning hub:** educational articles (pricing, retention, safety) to capture informational intent.
8. **Location pages:** only if the owner confirms target markets (F-03 MISSING).
9. **Schema:** Service, FAQPage, BreadcrumbList, WebSite; `sameAs` once socials exist.
10. **Careers:** separate role pages (e.g. "remote OnlyFans chatter jobs") if hiring volume justifies it.

## 6. Pre-launch SEO blockers (observed, must fix before launch)

- Placeholder domain in canonical, OG, sitemap, robots, JSON-LD.
- Placeholder email in JSON-LD and pages.
- Placeholder legal pages.
- Stock imagery only.

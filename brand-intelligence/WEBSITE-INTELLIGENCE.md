# Website Intelligence: Master Document

Start here. This folder is the knowledge base for anyone (human or AI) writing OuraNoir copy. Audit date 13 December 2026, site version `a80b14d` (pre-launch). It is an audit only: no website file was changed and no new copy was written.

## The documents

| File | Use it for |
|---|---|
| [APPROVED-FACTS.md](APPROVED-FACTS.md) | **The source of truth.** Every claim with status (VERIFIED / UNVERIFIED / INFERRED / MISSING) and a reuse rule. Check here before writing any claim |
| [BUSINESS-PROFILE.md](BUSINESS-PROFILE.md) | What OuraNoir is, its model and positioning |
| [PRODUCT-SERVICE-CATALOG.md](PRODUCT-SERVICE-CATALOG.md) | Every service with exact names, descriptions and status; naming inconsistencies |
| [AUDIENCE-PROFILES.md](AUDIENCE-PROFILES.md) | Five audiences: problems, needs, objections |
| [BRAND-VOICE-GUIDE.md](BRAND-VOICE-GUIDE.md) | How the site writes today, with 10 examples |
| [WEBSITE-PAGE-INVENTORY.md](WEBSITE-PAGE-INVENTORY.md) | Tech stack and every page, section by section |
| [SEO-CONTENT-AUDIT.md](SEO-CONTENT-AUDIT.md) | SEO implementation, overlap, gaps (observed vs recommended) |
| [CTA-CONVERSION-MAP.md](CTA-CONVERSION-MAP.md) | Every CTA, form, contact method and journey |
| [CONTENT-GAPS-AND-QUESTIONS.md](CONTENT-GAPS-AND-QUESTIONS.md) | What's missing and the questions for the owner, prioritised |

## How it fits together

**The business.** OuraNoir is an OnlyFans creator management agency founded by a creator (she) and her partner after bad experiences with several agencies. It runs on an in-house team of about 70+ people across nationalities and time zones, which handles everything for creators, including their accounts and data. The operation works well enough that OuraNoir also white-labels chatting, marketing and traffic to other agencies. The founder now oversees the agency and makes sure every signed creator is looked after. **The founders remain anonymous by choice.**

**The brand.** Positioned as the trustworthy exception in a distrusted industry: *creator-founded, fully in-house, creator-owned*. The voice is protective, warm and plain-spoken with a premium look (Noir, Gold & Azure; Aura Ring logo; hand-drawn notes on creator pages).

**The audiences.** Creators are primary (header nav, most content). Agencies, job seekers, partners and investors are reached via the footer, each with its own page, form and tone.

**The website's job.** Turn creators into applications (`apply/`, a 5-step form with ID verification) and capture B2B, careers, partner and investor enquiries through forms. Trust is built through commitments (the Creator Promise, comparison table, founder story) rather than proof. Proof (results, testimonials, company details, commission) is the main gap.

## Final review checklist

1. **Pages inspected:** all 14 (12 public pages, internal `brand.html`, 404) plus the React application form source, all three PHP handlers, `private/lib.php`, build script settings, sitemap, robots, manifest, site config, stock-photo credits, README. ✔
2. **Service inventory:** 8 creator services, 6 agency services, 6 careers roles, 6 partner types, 3 investor "streams". ✔
3. **Conflicts checked:** 12 inconsistencies listed in CONTENT-GAPS §B (processes, reply times, naming, "early stage", meta wording, anonymity TODOs, placeholders). ✔
4. **Every approved fact has a source:** each fact row names its page/file and evidence (owner statement or code). ✔
5. **Cross-document consistency:** all documents reference the same fact IDs (F-01…F-96). ✔
6. **Not inspected / unavailable:** live site and analytics (no domain); ranking data; owner documents (contracts, reports, registration); the earlier Lovable draft (outside this repo); videos (none exist).

## What we learned (summary)

- The **core story is strong and owner-confirmed**: creator-founded, partner co-founded, 70+ in-house team, accounts and data handled in-house only, white-label services proven with other agencies, and creator protections the owner says are true.
- Much of the **detail is unconfirmed**: 24/7, platforms, reply times, every service bullet, the dedicated manager, "5 minutes", investor claims.
- The site has **no proof yet**: no commission, testimonials, results, company identity or real photos.
- **Three creator pages overlap heavily** (Home, Creators, Services) with duplicated sections and three different process descriptions.
- Founders must stay anonymous; two TODO comments still ask for their names and photos.

## Most important unanswered questions

1. What is the commission, who gets paid first, and what are the contract and exit terms?
2. What is the legal entity and country (for Terms, Privacy and the footer)?
3. Can we say 24/7? Which reply time is true?
4. Are there results or testimonials we may show (anonymised, with permission)?
5. When will the full brand story be shared, and may it mention "abuse" explicitly?

Copywriting should not start until the owner has reviewed these findings.

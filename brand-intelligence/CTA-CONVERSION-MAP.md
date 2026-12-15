# CTA & Conversion Map

## 1. Primary conversion goals by page

| Page | Primary goal | Mechanism |
|---|---|---|
| Home, Creators, Services, About | Creator application | Link to `apply/` |
| Apply | Submit application | React form → `apply/process_form.php` |
| Agencies | Discovery call request | Form → `enquiry.php` (`form_type=agency`) |
| Careers | Job application | Form → `enquiry.php` (`careers`) |
| Partnerships | Partnership proposal | Form → `enquiry.php` (`partnership`) |
| Investors | Investor information request | Form → `enquiry.php` (`investor`) |
| Contact | General message | Form → `contact.php` |
| Privacy, Terms | Data/legal question | Link → `contact.html` |
| 404 | Recover visitor | Links → home, apply |

## 2. CTA inventory (exact labels)

| Label | Destination | Where |
|---|---|---|
| **Apply Now** | `apply/` | Header (every page) |
| **Apply now →** | `apply/` | Footer, Creators column |
| **Start Your Application** | `apply/` | Home hero; creator CTA block (home, creators, services); creators hero + process + eligibility; services hero + eligibility; about hero + story; about CTA block; contact "Ready to join?"; 404 |
| **See How It Works** | `#process` | Home hero, creators hero |
| **See All Services** | `#services-list` | Services hero |
| **What We Stand For** | `#values` | About hero |
| **Send A Message** | `#contactForm` | Contact hero |
| **Apply As A Creator** | `apply/` | Contact hero |
| **Send Message** | submit → `contact.php` | Contact form |
| **Book A Discovery Call** | `#enquiry` | Agencies hero, agency CTA block |
| **See What We Offer** | `#agency-services` | Agencies hero |
| **Request A Discovery Call** | submit → `enquiry.php` | Agencies form |
| **Apply For A Role** | `#enquiry` | Careers hero, careers CTA block |
| **See Open Roles** | `#roles` | Careers hero |
| **Submit My Application** | submit → `enquiry.php` | Careers form |
| **Propose A Partnership** | `#enquiry` | Partnerships hero, partner CTA block |
| **Ways To Partner** | `#partner-types` | Partnerships hero |
| **Send Partnership Proposal** | submit → `enquiry.php` | Partnerships form |
| **Request Investor Information** | `#enquiry` | Investors hero |
| **Our Business Model** | `#model` | Investors hero |
| **Request Information** | `#enquiry` / submit | Investors CTA block; investors form button |
| **Contact Us About Your Data** | `contact.html` | Privacy |
| **Ask Us A Question** | `contact.html` | Terms |
| **Back To Homepage** | `/index.html` | 404 |
| Agencies / Careers / Partners / Investors | respective pages | Home "Not a creator?" strip |
| **Continue to {next step}** | next form step | Apply form |
| **Back to OuraNoir** / **Submit Another Application** | home / restart | Apply success screen |
| **Cookie settings** / **Change cookie settings** | consent dialog | Footer, privacy |

Reassurance micro-copy next to CTAs: "free & takes 5 min" (home hero), "free & no obligation" (creator CTA), "just 20 minutes" (agency CTA), "3-minute form" (careers CTA), "Reply within 2–3 business days · NDA on request" (partner CTA).

## 3. Forms

| Form | Fields (required *) | Consents | Success message | Notification subject |
|---|---|---|---|---|
| **Creator application** (`apply/`) | Personal: First Name*, Last Name*, Stage Name, Date of Birth* (18+ enforced), Email*, Phone* (country code), Location (City, Country), Tell us about yourself · Social (optional): Instagram, Twitter/X, TikTok, Existing OnlyFans Username, Other platforms, Approximate following · Experience: Experience Level*, Content types, Weekly Availability*, Goals on OnlyFans · Photos: 1–5 photos*, ID document* | 18+ & Terms/Privacy*; consent to be contacted by email/phone/message*; accuracy confirmation* | "Application Submitted! … within 2-3 business days." | "New Model Application: {name}" |
| **Agency enquiry** | Name*, Work Email*, Agency Name*, Website/Social, Creators Managed* (1-5/6-15/16-50/50+), Timeline, Services (6 checkboxes), Anything Else? | Privacy* | "Thanks, {first}! … within 2–3 business days." | Agency enquiry |
| **Careers application** | Full Name*, Email*, Role*, Experience*, Country*, Hours Per Week*, Languages*, Portfolio/LinkedIn/CV link, Why Are You A Great Fit?* | 18+*, Privacy* | "… within 5 business days." | Job application |
| **Partnership proposal** | Name*, Email*, Company/Brand*, Website, Type Of Partnership*, Your Idea* | Privacy* | "… within 2–3 business days." | Partnership |
| **Investor request** | Name*, Email*, Organisation, Investor Type*, Indicative Investment Range, Your Interest* | Privacy* | "… within 2–3 business days." | Investor enquiry |
| **Contact** | Name*, Email*, Subject (5 options), Message* | Privacy* | "Thanks, {name}! … within 2–3 business days." | Contact form: {subject} |

All forms: honeypot field `website`, minimum fill time, rate limit, optional Cloudflare Turnstile; submissions stored privately and emailed to a notify address (configured server-side, not yet set).

## 4. Contact methods

Email `hello@example.com` (placeholder) in footer, contact, partnerships, privacy, terms and the apply success screen. **No** phone, WhatsApp, Telegram, live chat, booking link (e.g. Calendly), social profiles or postal address. Competitors commonly offer WhatsApp and booking links.

## 5. Lead generation mechanisms

Present: the five forms + creator application. **Absent:** lead magnet (guide, checklist), free page audit, earnings estimator, newsletter, booking calendar, retargeting (analytics only after consent).

## 6. Trust signals present

Written contract / You own your account / Confidential & 18+ (chips, footer); The OuraNoir Creator Promise (6); comparison table; founder story; proof bar (70+, 24/7, 100% in-house, white-label); "Reviewed personally"; reply-time promises; NDA mentions; privacy policy and cookie consent; age verification; securities disclaimer.

**Absent:** testimonials, case studies, results, client/press logos, company registration, named contact person, reviews, certifications, published commission.

## 7. Objections addressed

Ownership, fees, lock-in, reporting, boundaries, privacy of application, follower count needed, reply time, how OuraNoir is paid (partly), agency confidentiality and pilot risk.

## 8. Customer journeys

**Creator:** Search/social → Home (hero, story, in-house, promise) → [Creators or Services or About] → Apply Now → 5-step form → success → email within 2–3 business days → intro call → written agreement → launch (per home process).
**Agency:** Footer/"Not a creator?" or search → Agencies → services → form "Request A Discovery Call" → reply 2–3 days → discovery call → audit & proposal → pilot → scale.
**Job seeker:** Footer → Careers → roles → form → reply (2–3 or 5 days) → skills test → interview → training.
**Partner / Investor:** Footer → page → form → private follow-up.

## 9. Conversion observations (no copy written)

- Creator pages repeat the same CTA up to 4–5 times; there is one conversion path (full application) and no lower-commitment option.
- Agencies are invited to "Book A Discovery Call", but the action is a form, not a calendar booking.
- Reply-time promises differ between pages (2–3 business days, 5 business days, "usually within a week").
- The commission FAQ answer defers to the intro call; this is the most common pre-application question in the category.

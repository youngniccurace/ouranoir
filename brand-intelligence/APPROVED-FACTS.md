# Approved Facts

The single source of truth for claims future copy may make. **If a claim is not in this file, do not publish it.**

Audit date: 13 December 2026 · Audited version: commit `a80b14d` on branch `claude/clever-mendel-e99653` (site not yet live; domain is the placeholder `https://www.example.com`).

## How to read this file

**Provenance, important.** Most of the current website copy was drafted during development (by Claude, working from a free HTML template, an earlier Lovable draft of the site and the owner's representative's instructions). Copy existing on the site is therefore **not** evidence that a claim is true. The only owner input received so far came through the owner's representative in the project conversation (November 2026). No documents (contracts, reports, statements, registrations) were available to the audit.

| Status | Meaning here |
|---|---|
| **VERIFIED** | Either confirmed in writing by the owner's representative, or provable from the website's own code/behaviour. Source is named. No third-party documentary evidence exists for any claim. |
| **UNVERIFIED** | On the website, but nobody has confirmed it. Needs owner approval before reuse. |
| **INFERRED** | A reasonable reading of confirmed facts, not itself confirmed. |
| **MISSING** | Needed for marketing but not found anywhere. |

"Reuse" column: **Yes** = safe to reuse as worded; **Approve** = get owner sign-off first; **No** = do not use.

Owner statements quoted below come from the representative's messages of November 2026 ("the promises are true, everything is in-house …").

---

## 1. Identity & ownership

| ID | Claim (exact wording where on site) | Source | Evidence | Status | Reuse |
|---|---|---|---|---|---|
| F-01 | Business name: **OuraNoir** | `tools/build_pages.py` `BUSINESS_NAME`; all pages | Owner's brand; marked "TODO: legal/trading name if different" | VERIFIED (trading name) | Yes |
| F-02 | Legal entity name, registration number, registered address | Privacy/Terms placeholders `[OuraNoir — full legal entity name…]`; `COMPANY_INFO = ""` | — | MISSING | — |
| F-03 | Country of operation / governing law | Terms §11 placeholder "[country, e.g. Kenya]"; Privacy §4/§9 mention Kenya only as examples; form placeholders "Nairobi, Kenya", "+254" | Placeholders only | MISSING. Do **not** infer Kenya | No |
| F-04 | "OuraNoir was founded by a creator who lived the problem first-hand." / "Our founder is a creator herself." | `index.html#story`; `about.html` | Owner rep: the owner "is a creator herself" | VERIFIED (owner) | Yes |
| F-05 | The founder "was managed by several agencies" before starting OuraNoir | `index.html#story`; `about.html` | Owner rep: "started it after being managed with several agencies" | VERIFIED (owner) | Yes |
| F-06 | Problems she experienced: "missed deadlines, ran inefficient operations and didn't look after her" (home) / "missed timing, inefficient operations and too little care for the creator" (about) | `index.html#story`; `about.html` | Owner rep named timing problems, inefficiency and abuse | VERIFIED (owner), but the site **softens "abuse"**. Owner to choose wording | Approve |
| F-07 | She founded it "together with her partner" | `index.html#story`; `about.html` | Owner rep: "she and her partner … decided to start and run the agency" | VERIFIED (owner) | Yes |
| F-08 | Founder's current role: oversees the agency and makes sure every signed creator is taken care of; she also runs her own creator business | Not on site | Owner rep, latest message | VERIFIED (owner) | Approve (not yet used) |
| F-09 | Founders' names, photos, faces, nationalities/origins | TODO comments in `tools/content/index.html:57`, `about.html:34` ask for names and photos | Owner rep: owners "want to remain unknown, no faces"; "don't mention origins" | **RESTRICTED. Never publish.** (Origins were shared privately and are deliberately not recorded here.) | No |
| F-10 | Full brand story | — | Owner rep: "I will share the story soon" | MISSING (pending) | — |
| F-11 | Year founded / years in operation | — | — | MISSING | — |

## 2. Team & operating model

| ID | Claim | Source | Evidence | Status | Reuse |
|---|---|---|---|---|---|
| F-20 | "70+ person in-house team" | Home hero, proof bar, story, system, compare table; creators, careers, investors, agencies heroes; footer; meta description | Owner rep: "a team of about 70+" | VERIFIED (owner: "about 70+") | Yes |
| F-21 | Team spans "different nationalities and time zones" | About; careers hero; investors | Owner rep | VERIFIED (owner) | Yes |
| F-22 | Team functions include traffic, content management, analytics "etc." | About; home system diagram | Owner rep listed "driving traffic, content management, analytics etc." | VERIFIED (owner). Full list of functions MISSING | Yes |
| F-23 | "All those are actually their team" / "100% in-house — no outsourcing" | Home proof bar; compare table | Owner rep: "everything is in-house"; "all those are actually their team" | VERIFIED (owner) | Yes |
| F-24 | "Creators' accounts and data stay with our in-house team only." / "Your account and data are handled by our in-house team only." | About; home `#in-house` | Owner rep: "all data and things like account related to the creator, are run by in house team" | VERIFIED (owner) | Yes |
| F-25 | White-label services offered to other agencies: chatters, marketing, traffic | Home story & proof bar ("White-label partner to other agencies"); agencies; investors | Owner rep: "they now even white label some services like chatters, marketing, traffic etc." | VERIFIED (owner) | Yes |
| F-26 | The system "works so well that other agencies now use our chatting, marketing and traffic services under their own brand" | Home story; about | Owner rep: "it [is] so efficient they now even white label…" | VERIFIED (owner) | Yes |
| F-27 | "24/7" / "around the clock" / "coverage across time zones" | Home hero, proof bar, system, compare; footer; meta; agencies; services ("24/7 messaging in your voice") | Owner rep confirmed multiple time zones; **24/7 itself was never stated** | INFERRED | Approve |
| F-28 | "Trained and vetted. Every chatter and specialist follows our quality standards and NDA." | Home `#in-house` | — | UNVERIFIED | Approve |
| F-29 | "trained on one playbook" / "Documented playbooks, training and reporting" | Home; investors | — | UNVERIFIED | Approve |
| F-30 | Agencies: "Proven on our own roster" / "Already white-labelled by agencies" | Agencies hero chip | Owner rep confirms white-label (F-25); "proven" is an interpretation | INFERRED | Approve |
| F-31 | Agencies: "dedicated team leads" on scale-up; work "fully under your brand"; "NDA available before we see any account data" | Agencies | — | UNVERIFIED | Approve |
| F-32 | Number of creators managed / roster size | Partnerships: "Access to a growing roster. Creators across niches" | — | MISSING (number); "growing roster across niches" UNVERIFIED | Approve |

## 3. Creator commitments ("The OuraNoir Creator Promise")

Owner rep, after reviewing the site: **"the promises are true"**. This covers the six promise cards (home `#promise`, creators `#promise`). Wording-level details inside them are listed separately where they go beyond the headline.

| ID | Claim (exact) | Source | Status | Reuse |
|---|---|---|---|---|
| F-40 | "You own your account. Your page, content, fans and earnings are yours. We never take ownership of your account." | Home, creators; footer "You own your account"; FAQ | VERIFIED (owner) | Yes |
| F-41 | "Transparent commission. One clear rate, agreed up front. No hidden fees and no surprise deductions." | Home, creators; compare "One transparent rate" | VERIFIED (owner). The **rate itself is MISSING** (F-60) | Yes |
| F-42 | "Fair, written terms. A plain-language contract, including a clear notice period if you ever want to leave." | Home, creators; "Written contract(s)" chips; process step "Clear Agreement" | VERIFIED (owner). Notice period length MISSING | Yes |
| F-43 | "Regular reporting. Earnings, growth and what we're doing next — shared with you on a fixed schedule." | Home, creators, services, about | VERIFIED (owner). Frequency MISSING | Yes |
| F-44 | "Your boundaries, always. You decide what you create. We never pressure you…" | Home, creators, about (Respect) | VERIFIED (owner) | Yes |
| F-45 | "Privacy & protection. NDAs for our whole team, discreet handling of your ID and personal data, leak monitoring." | Home, creators | VERIFIED (owner, as part of the promises) | Yes |
| F-46 | "These are the commitments we put in every contract." | Home, creators | VERIFIED (owner, as part of the promises). No contract seen | Approve |
| F-47 | "This industry has earned its bad reputation." | Home, creators | Opinion consistent with F-06 | INFERRED | Yes |

## 4. Services (claims about what is delivered)

| ID | Claim | Source | Status | Reuse |
|---|---|---|---|---|
| F-50 | Services listed for creators: revenue optimization/account management, content strategy, fan engagement (chatting), social media growth, promotion & marketing, branding, privacy & protection, analytics & reporting | `service.html`, `creators.html` | Categories consistent with owner's "everything in-house"; individual bullet items UNVERIFIED | Approve |
| F-51 | Social platforms worked on: "Instagram, TikTok, X and Reddit" | Creators, services, home diagram ("Reddit, X, TikTok & IG"), agencies, careers | UNVERIFIED | Approve |
| F-52 | "Leak monitoring and takedown requests", "Geo-blocking and account security advice" | Services | Leak monitoring VERIFIED via F-45; takedowns & geo-blocking UNVERIFIED | Approve |
| F-53 | "A dedicated manager. One main point of contact who knows your page inside out." / "One team, one point of contact." | About; home | UNVERIFIED | Approve |
| F-54 | "We work with new creators as well as experienced ones." / "Whether you're starting from zero or already earning" | Creators FAQ; about | UNVERIFIED (the form accepts "New to Content Creating") | Approve |
| F-55 | Agency services: 24/7 chatting teams, traffic & promotion, back-office & operations, strategy & consulting, creator onboarding, white-label support | `agencies.html`, `enquiry.php` | Chatting/traffic/marketing white-label VERIFIED (F-25); back-office, consulting, onboarding UNVERIFIED | Approve |
| F-56 | Agency engagement: discovery call ("20 minutes, no pitch deck needed") → audit & proposal → pilot ("one creator or one service") → scale; "on retainer or per service" (investors) | Agencies; investors | UNVERIFIED | Approve |

## 5. Pricing & terms

| ID | Item | Source | Status |
|---|---|---|---|
| F-60 | Creator commission rate / model | Creators FAQ: "We work on a commission basis that is agreed with you up front…" (marked `TODO: replace with your real commission terms`) | MISSING. Commission **basis** VERIFIED via F-41 |
| F-61 | Agency pricing (retainer / per service) | Investors "on retainer or per service" | MISSING (and the model itself UNVERIFIED) |
| F-62 | Contract length, notice period, exit cost | — | MISSING |
| F-63 | Applying is "free", "no obligation", "confidential" | Home hero note, CTA | INFERRED (no fee is collected by the form; obligation/confidentiality not confirmed) |

## 6. Process, response times & eligibility

| ID | Claim | Source | Status | Reuse |
|---|---|---|---|---|
| F-70 | Creators must be 18+ and provide a government-issued photo ID; ID is used to verify age | Creators/services "You'll need"; apply form; `apply/process_form.php` rejects under-18 DOB and requires an ID image | VERIFIED (code) | Yes |
| F-71 | Application "takes about 5 minutes" / "free & takes 5 min" | Home, creators, CTA, apply meta | UNVERIFIED (form has 5 steps incl. photo + ID upload; not timed) | Approve |
| F-72 | Application asks for 1–5 photos (max 10 MB each, JPG/PNG/WEBP/GIF/HEIC) | `apply/process_form.php` | VERIFIED (code) | Yes |
| F-73 | Applications and uploads are stored in a private, non-web-accessible area | Privacy §8; `private/lib.php` storage | VERIFIED (code). Hosting not yet chosen | Yes |
| F-74 | "Every application is reviewed personally — no bots, no templates." / "a real person reads every application" | Home, creators, about CTA, careers | UNVERIFIED | Approve |
| F-75 | Creator reply time: "within 2–3 business days" | Creators hero & FAQ, success message, contact | UNVERIFIED | Approve |
| F-76 | Careers reply time: "within 5 business days" (sidebar, PHP success message) **and** "within 2–3 business days" (form footnote) | Careers; `enquiry.php` | UNVERIFIED and **CONFLICTING** | Approve |
| F-77 | Investor reply: "From our founders, usually within a week" vs form footnote "2–3 business days" | Investors | UNVERIFIED and **CONFLICTING** | Approve |
| F-78 | Careers: "Fully remote", "Flexible hours", "Real training", "Performance-based pay", skills test, video interview | Careers (pay/perks marked `TODO: confirm`) | UNVERIFIED | Approve |
| F-79 | Spam protection on all forms (honeypot, time trap, rate limit, optional Cloudflare Turnstile) | `private/lib.php` | VERIFIED (code) | Internal only |

## 7. Investor-page claims

| ID | Claim | Status | Reuse |
|---|---|---|---|
| F-80 | "Three connected revenue streams": creator management (revenue share), agency services, talent & teams | INFERRED from F-25/F-41; "talent & teams" as a revenue stream is UNVERIFIED | Approve |
| F-81 | "Compliance first. Age verification, consent and data protection built in." | Age verification VERIFIED (F-70); rest UNVERIFIED | Approve |
| F-82 | "Early stage. An opportunity to shape the business as it grows." | UNVERIFIED (and in tension with "70+ team" / "Built To Scale") | Approve |
| F-83 | Revenue, growth, roster figures | MISSING (`TODO: add verified figures`) | — |
| F-84 | Disclaimer: "not an offer to sell, or a solicitation of an offer to buy, any securities" | Present; legal review MISSING | Approve |

## 8. Proof that does not exist yet

| ID | Item | Status |
|---|---|---|
| F-90 | Testimonials | MISSING (none on the site) |
| F-91 | Case studies / creator results / earnings figures | MISSING |
| F-92 | Awards, press mentions, certifications, memberships | MISSING |
| F-93 | Partnerships, platform integrations, tools used | MISSING |
| F-94 | Agency clients (count or names) for white-label | MISSING (existence VERIFIED, F-25) |
| F-95 | Contact details: email `hello@example.com`, socials, phone | Placeholders. MISSING |
| F-96 | Photography | All 17 images are **temporary Unsplash stock** (`img/stock/CREDITS.md`). They do **not** show OuraNoir creators or staff and must never be captioned as such |

## 9. Restrictions for future copy

1. Never name, picture or describe the nationality or origin of the founders (F-09). Copy should keep the spotlight on creators.
2. Do not invent numbers: no earnings, growth percentages, roster size, years, ratings or "top X%" claims until F-83/F-90–F-94 are supplied.
3. Use "about 70+" / "70+": not a more precise number.
4. Do not describe stock photos as real creators, team members or offices.
5. Do not imply a location (e.g. Kenya) from placeholder text.
6. Items marked **Approve** need explicit owner sign-off before reuse.

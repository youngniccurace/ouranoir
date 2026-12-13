# Content Gaps & Questions for the Business Owner

Prioritised. **P1** = blocks launch or trust; **P2** = needed for persuasive copy; **P3** = improves depth. Fact IDs refer to [APPROVED-FACTS.md](APPROVED-FACTS.md).

## A. Factual gaps (information only the owner can supply)

### P1
1. **Commission:** What is the rate or model (flat %, tiered, retainer)? Is it on gross or net? Who receives OnlyFans payouts (the creator first, or the agency)? (F-60; creators FAQ TODO)
2. **Contract terms:** Minimum term, notice period length, any exit fee? (F-42, F-62)
3. **Legal entity:** Registered name, number, registered address, country; governing law for Terms; data-protection jurisdiction for Privacy. (F-02, F-03). The Kenya references are template placeholders only.
4. **Public contact details:** Email, socials, and do you want WhatsApp/Telegram/phone or a booking link? (F-95)
5. **24/7:** Can "24/7 / around the clock" be stated? It is on the homepage, footer and meta but was never explicitly confirmed. (F-27)
6. **Reply times:** One standard for creators, agencies, careers, investors? The site currently says 2–3 business days, 5 business days and "usually within a week". (F-75–F-77)
7. **Brand story:** The full story you plan to share. And: may the site say the founder experienced *abuse* at previous agencies, or keep the softer "didn't look after her"? (F-06, F-10)
8. **Founder's role wording:** May the site say she "oversees every creator's care" while running her own creator business? (F-08)

### P2
9. **Proof:** Any creator results that can be shown (anonymised, with permission, with dates and gross/net stated)? Any testimonials? (F-90, F-91)
10. **White-label proof:** How many agencies use the white-label services? Can any be referenced, even anonymously? (F-94)
11. **Roster:** How many creators are managed, and what niches? (F-32)
12. **Founded:** Year founded / years operating. (F-11)
13. **Service scope:** Confirm each listed service is actually delivered, especially takedowns/DMCA, geo-blocking advice, branding, shoot planning, back-office, consulting, onboarding. (F-50–F-55)
14. **Platforms:** Confirm Instagram, TikTok, X, Reddit, and others? Any platforms besides OnlyFans (Fansly, Fanvue…)? (F-51)
15. **Dedicated manager:** Does each creator get one named point of contact? (F-53)
16. **Reporting cadence:** Weekly or monthly? (F-43)
17. **Creator eligibility:** Countries accepted? Beginners accepted? Faceless/anonymous creators accepted? (F-54)
18. **Team details:** Full list of functions (owner said "traffic, content management, analytics etc."); training/vetting process; NDAs for all staff. (F-22, F-28, F-29)
19. **Agency pricing model:** Retainer, per service, revenue share? Is the discovery call really ~20 minutes? (F-56, F-61)

### P3
20. **Careers:** Pay structure, employment type, shift patterns, required languages, equipment. (F-78)
21. **Partnerships:** Any existing partners or partnership types you actually want? (F-93)
22. **Investors:** Do you want an investors page at all at this stage? If yes, which figures can be shared, and is the business "early stage"? (F-82, F-83)
23. **Press, awards, memberships** (e.g. industry support organisations). (F-92)
24. **Photography:** Real (non-identifying) photos of the workspace, team at work (no faces if preferred), or creators who consent. All current images are stock. (F-96)

## B. Inconsistencies found on the site

| # | Issue | Where |
|---|---|---|
| 1 | Three different 4-step processes for the same creator journey | Home vs Creators vs Services `#process` |
| 2 | Reply times conflict: 2–3 vs 5 business days (careers); 2–3 days vs "usually within a week" (investors) | Careers sidebar & `enquiry.php`; investors sidebar |
| 3 | Chatting has 5+ names; traffic is a headline pillar but not a named creator service | See [PRODUCT-SERVICE-CATALOG.md](PRODUCT-SERVICE-CATALOG.md) §G |
| 4 | "Early stage" vs "Built To Scale" and a 70+ team | Investors |
| 5 | "creator-first" (about meta, apply meta) vs "creator-founded" (home, footer) | Meta descriptions |
| 6 | TODO comments request founders' names and photo, which conflicts with the anonymity decision | `tools/content/index.html:57`, `about.html:34` |
| 7 | Founders are anonymous, but the investors page promises a "Personal reply from our founders" / "Speak with our founders" (acceptable privately; confirm) | Investors |
| 8 | Title Case vs sentence case headings; UK vs US spelling | Site-wide |
| 9 | Form placeholders "Nairobi, Kenya" / "+254…" imply a location not confirmed | Apply form, validation message |
| 10 | Internal notification email says "New Model Application" while the site avoids "model" | `apply/process_form.php` |
| 11 | README describes `index.html` as a "hub" and says the commission answer is in the "homepage FAQ" (it is on the Creators page) | `README.md` |
| 12 | Nav "How It Works" points to the Creators page process, not the homepage one | Header |

## C. Copywriting & positioning opportunities (not written; for later)

- **Differentiation:** "70+ in-house" alone is matched by at least one competitor ("75+ international team"). The combination of *creator-founded + fully in-house + trusted by other agencies (white-label)* is distinctive and currently under-used outside the homepage.
- **Anonymity as a value:** "the spotlight stays on creators" could become an explicit brand principle (owner's own words: "it's not about them, it's about the creators").
- **Transparency:** publishing commission and exit terms would directly answer the category's biggest fear and match the founder's story.
- **Proof architecture:** a results format (start point → result → period, gross/net, permission) is ready to use once data exists.
- **Generic statements to sharpen later:** "Built For Creators Who Want More", "Partnerships Done Properly", "Built To Scale", "Win-win by design".
- **Audience gap:** existing creator clients (contact subject option) have no content.

## D. Owner approval needed before reuse

Every row marked **Approve** in [APPROVED-FACTS.md](APPROVED-FACTS.md), in particular: 24/7 (F-27), trained/vetted/NDA (F-28), "Proven on our own roster" (F-30), service bullets (F-50–F-56), reply times (F-75–F-77), "5 minutes" (F-71), investor claims (F-80–F-84).

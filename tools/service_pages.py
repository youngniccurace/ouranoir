"""
Individual service pages (one per service) for the OuraNoir site.

Each entry below becomes its own page, built from one shared template by build_pages.py.
Copy rules (see brand-intelligence/COPYWRITER-BRIEF.md):
  * UK English; "creator", never "model".
  * No invented numbers, results, testimonials or locations. The only team figure is "70+".
  * Don't say "24/7", name a fixed reply time or quote commission/notice terms here:
    those still need the owner's confirmation.
  * The founders stay anonymous.

audience: "creator" pages lead to the application form; "agency" pages are for agencies only
and lead to the discovery-call form on agencies.html.
"""
from __future__ import annotations

SERVICES = [
    {
        "key": "account-management", "file": "onlyfans-account-management.html", "audience": "creator",
        "name": "Account management", "icon": "user-tie", "img": "page-about",
        "title": "OnlyFans Account Management | OuraNoir",
        "description": "Day-to-day OnlyFans account management by an in-house team: planning, posting, pricing and promotions, coordinated within your boundaries. Your page stays yours.",
        "h1": "OnlyFans account management, <em>handled day to day.</em>",
        "lead": "The planning, coordination and daily decisions that keep your page running properly, handled by our in-house team so nothing falls between the gaps.",
        "chip": ("One team, one plan", "Every service coordinated"),
        "intro_h2": "The work that holds <span class=\"text-primary\">everything together.</span>",
        "intro": "Chatting, content, marketing and traffic only work when someone is joining them up. Account management is that job: it keeps your page organised, consistent and moving in one direction, while you stay in charge of the decisions that matter.",
        "included": [
            ("tasks", "Daily page operations", "Posting schedules, messages, promotions and housekeeping kept on track."),
            ("coins", "Pricing and promotions", "Subscription prices, bundles and offers planned around your audience, not guessed."),
            ("layer-group", "Coordination across services", "Chatting, content, marketing and traffic working from the same plan."),
            ("file-alt", "Clear updates", "You always know what's been done, what's next and why."),
        ],
        "outcomes": [
            "Your page runs consistently, even on the days you're busy creating",
            "Decisions are made within the terms and boundaries you've agreed",
            "Fewer dropped balls between people and platforms",
            "More time for content and for your life outside it",
        ],
        "steps": [
            ("Review", "We look at where your page is today: what's working, what isn't and what you want from it."),
            ("Plan", "We agree priorities, boundaries and a working rhythm with you."),
            ("Run and refine", "Our team handles the day to day and adjusts as the numbers come in."),
        ],
        "faqs": [
            ("Do I still own my account?", "Yes. Your page, content and earnings stay yours. We work within the permissions you agree to."),
            ("Will I still have a say in what happens?", "Always. You set the boundaries and approve the direction. We handle the work inside them."),
            ("Is account management separate from your other services?", "It sits behind all of them. It's how chatting, content, marketing and traffic stay joined up."),
        ],
        "related": ["chatting", "content-strategy", "analytics"],
    },
    {
        "key": "chatting", "file": "onlyfans-chatting.html", "audience": "creator",
        "name": "Chatting & fan communication", "icon": "comments", "img": "aud-careers",
        "title": "OnlyFans Chatting Service | Fan Messaging | OuraNoir",
        "description": "OnlyFans chatting handled by an in-house team, in your voice and within your limits. Consistent fan conversations that build relationships and revenue.",
        "h1": "OnlyFans chatting <em>in your voice.</em>",
        "lead": "Subscriber conversations handled by our in-house chat team, in your tone, within your boundaries and with your brand in mind.",
        "chip": ("In-house chatters", "No outsourced freelancers"),
        "intro_h2": "Where relationships <span class=\"text-primary\">turn into revenue.</span>",
        "intro": "Chatting is where much of an OnlyFans page's income is made, and where trust is lost fastest if it's handled badly. Our team keeps conversations personal, consistent and respectful, so fans keep coming back and you're not glued to your phone.",
        "included": [
            ("message-heart", "Personal fan conversations", "Replies that sound like you, not a script."),
            ("user-check", "Your voice and limits learned first", "We learn your tone, your boundaries and the things you never do before we start."),
            ("coins", "Thoughtful paid content offers", "Paid messages and custom requests handled with care, never pushy."),
            ("users", "Covered across time zones", "A team spread across time zones keeps conversations going."),
        ],
        "outcomes": [
            "Consistent conversations without them taking over your day",
            "Fans who feel looked after, not sold to",
            "Your boundaries respected in every message",
            "More time to create while relationships keep growing",
        ],
        "steps": [
            ("Voice and boundaries", "We learn how you talk, what you offer and what's off limits."),
            ("Hand-over", "Our chat team takes over conversations, following your guidelines."),
            ("Review together", "We share what's working and refine the approach with you."),
        ],
        "faqs": [
            ("Will fans be able to tell it isn't me?", "Our chatters learn your tone and personality before they start, and you can review and adjust the guidelines at any time."),
            ("Who are the chatters?", "They're part of our in-house team and work under an NDA. We don't pass your account to outside freelancers."),
            ("Can I set things they must never do?", "Yes. Your limits are written down before we start, and they're followed in every conversation."),
        ],
        "related": ["superfan-community", "account-management", "analytics"],
    },
    {
        "key": "content-strategy", "file": "onlyfans-content-strategy.html", "audience": "creator",
        "name": "Content strategy", "icon": "lightbulb", "img": "page-creators",
        "title": "OnlyFans Content Strategy | Niche & Brand Planning | OuraNoir",
        "description": "An OnlyFans content strategy built around your niche, your brand and what your audience responds to. A plan you can keep up with, within your boundaries.",
        "h1": "A content plan, <em>not a guessing game.</em>",
        "lead": "We help you define your niche, sharpen your brand and plan content around what your audience actually responds to, at a pace you can keep up.",
        "chip": ("Built around you", "Your niche, your limits"),
        "intro_h2": "Clear direction for <span class=\"text-primary\">every post.</span>",
        "intro": "Posting without direction rarely works. A good content strategy tells you what to make, when to post it and why, so your effort goes into the content that grows your page rather than content that disappears.",
        "included": [
            ("compass", "Niche and positioning", "A clear idea of who your page is for and what makes it yours."),
            ("camera", "Content planning", "A realistic calendar of what to create and when to post it."),
            ("lightbulb", "Ideas and briefs", "Themes, sets and ideas so you're never staring at a blank page."),
            ("chart-line", "Performance-led changes", "We look at what lands with your audience and adjust the plan."),
        ],
        "outcomes": [
            "Clear positioning instead of posting at random",
            "A plan you can realistically keep up with",
            "Content shaped around your boundaries, never beyond them",
            "Decisions backed by performance, not guesswork",
        ],
        "steps": [
            ("Discover", "We talk about your style, your audience and the content you're comfortable making."),
            ("Plan", "We build a content plan and calendar that fits your life."),
            ("Learn and adjust", "We track what performs and keep refining the plan with you."),
        ],
        "faqs": [
            ("Will you ask me to make content I'm not comfortable with?", "No. Your boundaries are agreed at the start and the plan is built inside them."),
            ("Can you help if I'm faceless or want to stay anonymous?", "Tell us on your application. We'll talk through what's possible for your page on the intro call."),
            ("Do I still create the content myself?", "Yes. You create; we plan, organise and help you get more from what you make."),
        ],
        "related": ["marketing", "account-management", "analytics"],
    },
    {
        "key": "marketing", "file": "onlyfans-marketing.html", "audience": "creator",
        "name": "Marketing & growth", "icon": "bullhorn", "img": "hero-bl",
        "title": "OnlyFans Marketing Agency | Social Media Growth | OuraNoir",
        "description": "OnlyFans marketing built around your brand and niche: social media planning, campaigns and growth, handled by an in-house team that knows your page.",
        "h1": "OnlyFans marketing that fits <em>your page.</em>",
        "lead": "A marketing plan built around your brand, your niche and your goals, on the channels that make sense for you. No one-size-fits-all playbook.",
        "chip": ("Brand-led marketing", "Planned, not improvised"),
        "intro_h2": "Get seen by <span class=\"text-primary\">the right people.</span>",
        "intro": "Great content doesn't grow a page on its own. Marketing puts you in front of people who'll want to subscribe, with a brand they'll recognise and remember. We plan it, run it and keep it joined up with everything else we do for you.",
        "included": [
            ("hashtag", "Social media planning", "What to post on your public platforms, and how it leads back to your page."),
            ("star", "Brand building", "A consistent look, voice and story that sets you apart."),
            ("rocket", "Campaigns and launches", "Planned pushes for new content, offers and milestones."),
            ("layer-group", "Joined-up growth", "Marketing that works with your chatting, content and traffic, not against it."),
        ],
        "outcomes": [
            "A clear marketing direction instead of guesswork",
            "A brand that people recognise across platforms",
            "Campaigns shaped around your page and your audience",
            "Growth that respects your boundaries and privacy",
        ],
        "steps": [
            ("Brand review", "We look at how you show up today and where the opportunities are."),
            ("Marketing plan", "We agree channels, themes and a schedule with you."),
            ("Launch and learn", "We run the plan, watch what works and do more of it."),
        ],
        "faqs": [
            ("Which platforms do you market on?", "It depends on your page and niche. We'll recommend the right mix on your intro call."),
            ("Do I need a big following to start?", "No. Apply and we'll tell you honestly whether we can help at the stage you're at."),
            ("How is marketing different from traffic?", "Marketing builds your brand and visibility; traffic focuses on bringing visitors to your page and turning them into subscribers. They work best together."),
        ],
        "related": ["traffic", "content-strategy", "revenue-diversification"],
    },
    {
        "key": "traffic", "file": "onlyfans-traffic.html", "audience": "creator",
        "name": "Traffic & audience growth", "icon": "chart-line", "img": "hero-br",
        "title": "OnlyFans Traffic & Subscriber Growth | OuraNoir",
        "description": "OnlyFans traffic and audience growth focused on subscribers who stay. Promotion handled by an in-house traffic team, aligned with your brand and boundaries.",
        "h1": "Traffic that turns into <em>subscribers.</em>",
        "lead": "Growing a page means getting the right people to it, not just more people. Our in-house traffic team works to bring in subscribers who are likely to stay.",
        "chip": ("Quality over quantity", "Subscribers who stay"),
        "intro_h2": "More of the <span class=\"text-primary\">right visitors.</span>",
        "intro": "Traffic is the steady flow of new people discovering your page. We find where your audience already spends time, bring them to you, and track which sources actually turn into paying subscribers.",
        "included": [
            ("search", "Audience research", "Where your future subscribers are and what gets their attention."),
            ("globe", "Promotion across sources", "Traffic from the sources that suit your niche and brand."),
            ("sync-alt", "Conversion funnels", "Clear paths from first look to subscription."),
            ("chart-pie", "Source tracking", "We measure which sources bring subscribers, then double down."),
        ],
        "outcomes": [
            "Promotion handled by a team that already knows your page",
            "Traffic aligned with your brand and boundaries",
            "Subscribers who are more likely to stay",
            "Growth that supports the rest of your account",
        ],
        "steps": [
            ("Research", "We study your niche and where your audience spends time."),
            ("Promote", "Our traffic team starts bringing visitors to your page."),
            ("Measure", "We track what converts and shift effort to what works."),
        ],
        "faqs": [
            ("Is your traffic team in-house?", "Yes. Traffic is handled by our in-house team, not passed on to outside promoters."),
            ("Will promotion put my privacy at risk?", "Your privacy and boundaries are agreed before we start, and every promotion respects them."),
            ("How will I know it's working?", "You'll see regular reports on where subscribers come from and how your page is growing."),
        ],
        "related": ["marketing", "analytics", "chatting"],
    },
    {
        "key": "analytics", "file": "onlyfans-analytics.html", "audience": "creator",
        "name": "Analytics & reporting", "icon": "chart-pie", "img": "aud-investors",
        "title": "OnlyFans Analytics & Reporting | OuraNoir",
        "description": "OnlyFans analytics and regular reporting: earnings, growth and what's working, explained clearly so decisions are based on evidence, not opinion.",
        "h1": "Numbers you can <em>actually use.</em>",
        "lead": "We track what's working and what isn't, then adjust. You get regular reports, so decisions about your page are based on evidence rather than opinion.",
        "chip": ("Regular reports", "Always know where you stand"),
        "intro_h2": "See what's working, <span class=\"text-primary\">and why.</span>",
        "intro": "Every part of your page leaves a trail of data: what fans buy, which posts land, where subscribers come from. We turn that into plain-English reports and use it to guide every other service.",
        "included": [
            ("coins", "Earnings tracking", "Subscriptions, tips and paid messages, tracked over time."),
            ("users", "Audience insights", "Who your fans are, what they respond to and when they're active."),
            ("chart-line", "Growth reports", "Clear, regular reports on how your page is performing."),
            ("adjust", "Strategy adjustments", "Insights fed straight back into chatting, content and marketing."),
        ],
        "outcomes": [
            "Regular reports on earnings and growth",
            "Plain-English explanations, not spreadsheets",
            "Strategy refined from real data",
            "Full visibility of what's happening on your page",
        ],
        "steps": [
            ("Baseline", "We record where your page is today so progress is measured honestly."),
            ("Track", "We follow the numbers that matter for your goals."),
            ("Report and adjust", "We share reports with you and act on what they show."),
        ],
        "faqs": [
            ("How often will I get reports?", "Reports are regular and on a fixed schedule, agreed with you when we start."),
            ("Can I see my earnings myself?", "Yes. Your account and its figures are always yours to see."),
            ("Do you publish creators' results?", "Never without permission. Your figures stay private unless you agree otherwise."),
        ],
        "related": ["account-management", "traffic", "strategy-sessions"],
    },
    {
        "key": "superfan-community", "file": "onlyfans-superfan-community.html", "audience": "creator",
        "name": "Community & superfan building", "icon": "heart", "img": "hero-center",
        "title": "OnlyFans Community & Superfan Building | OuraNoir",
        "description": "Build a loyal OnlyFans community. We help nurture your most engaged fans with care and consistency, within your boundaries, so they stay for the long run.",
        "h1": "Your most loyal fans, <em>looked after.</em>",
        "lead": "A small group of engaged fans often makes the biggest difference to a page. We help you recognise them, look after them and keep them close, within your boundaries.",
        "chip": ("Loyalty over churn", "Fans who stay for the long run"),
        "intro_h2": "Turn subscribers into <span class=\"text-primary\">a community.</span>",
        "intro": "New subscribers matter, but long-term fans are what make a page stable. Community and superfan building is about making people feel noticed and valued, so they renew, engage and stay.",
        "included": [
            ("star", "Recognising your top fans", "Knowing who your most engaged supporters are."),
            ("message-heart", "Personal attention", "Thoughtful follow-ups that make fans feel remembered."),
            ("crown", "Exclusive moments", "Special offers, early access and rewards for loyal fans, where it fits your brand."),
            ("users", "Community management", "A welcoming, respectful space around your page."),
        ],
        "outcomes": [
            "Fans who renew because they feel valued",
            "A steadier, more predictable page",
            "Loyalty built on respect, never pressure",
            "Clear limits on what fans can and can't expect",
        ],
        "steps": [
            ("Identify", "We find the fans who engage and support you most."),
            ("Nurture", "We plan how to recognise and reward them in your voice."),
            ("Sustain", "We keep the relationship consistent month after month."),
        ],
        "faqs": [
            ("Does this mean more work for me?", "Very little. Our team handles the day to day; you decide what's on offer."),
            ("Will fans expect more than I'm comfortable with?", "No. Your boundaries come first, and fans are only offered what you've agreed to."),
            ("How is this different from chatting?", "Chatting covers all your conversations; superfan building focuses on keeping your most loyal fans close over time."),
        ],
        "related": ["chatting", "revenue-diversification", "analytics"],
    },
    {
        "key": "strategy-sessions", "file": "onlyfans-strategy-sessions.html", "audience": "creator",
        "name": "1:1 strategy sessions", "icon": "compass", "img": "page-contact",
        "title": "1:1 OnlyFans Strategy Sessions | OuraNoir",
        "description": "One-to-one strategy sessions focused on your page and your goals: where you are, where you want to be and the plan to get there, with OuraNoir's team.",
        "h1": "One-to-one strategy, <em>focused on you.</em>",
        "lead": "Direct strategy sessions about your page, your goals and your plan. A space to ask questions, review progress and decide what's next together.",
        "chip": ("Your page, your goals", "Plans made together"),
        "intro_h2": "Time set aside for <span class=\"text-primary\">the bigger picture.</span>",
        "intro": "Day-to-day work keeps a page running; strategy decides where it's going. One-to-one sessions give you time with our team to step back, look at the numbers and agree the next steps.",
        "included": [
            ("chart-line", "Progress reviews", "What's changed since last time, and what it means."),
            ("map-signs", "Goal setting", "Clear goals for your page and the steps to reach them."),
            ("lightbulb", "Ideas and opportunities", "New directions, launches and ways to grow."),
            ("comments", "Open questions", "Anything you want to talk through, answered honestly."),
        ],
        "outcomes": [
            "A clear plan you understand and agree with",
            "Honest answers about your page",
            "Goals that fit your life, not just your numbers",
            "A team that listens before it acts",
        ],
        "steps": [
            ("Prepare", "We review your page and numbers before we meet."),
            ("Meet", "We talk through progress, questions and opportunities."),
            ("Act", "We agree next steps and put them into the plan."),
        ],
        "faqs": [
            ("How often are sessions?", "How often you meet is agreed with you when we start, based on your goals."),
            ("Who leads the sessions?", "Members of our in-house team who know your page."),
            ("Can I bring my own ideas?", "Please do. The sessions are about your goals, and your ideas shape the plan."),
        ],
        "related": ["analytics", "content-strategy", "account-management"],
    },
    {
        "key": "revenue-diversification", "file": "onlyfans-revenue-diversification.html", "audience": "creator",
        "name": "Revenue diversification", "icon": "coins", "img": "page-partners",
        "title": "Creator Revenue Diversification | Beyond OnlyFans | OuraNoir",
        "description": "Diversify your creator income beyond one platform: newsletters, shops and additional platforms where they fit your brand, planned with OuraNoir's team.",
        "h1": "More than one way <em>to earn.</em>",
        "lead": "Relying on a single platform is a risk. Where it fits your brand, we help you build extra income streams, so your business is steadier and less exposed.",
        "chip": ("Less reliance on one platform", "Only what fits your brand"),
        "intro_h2": "A steadier business, <span class=\"text-primary\">not just a bigger one.</span>",
        "intro": "Platforms change their rules, fees and reach. Diversifying means you're not starting from zero if one channel changes. We look at the options that make sense for your audience and help you add them carefully.",
        "included": [
            ("envelope", "Newsletters", "A direct line to your fans that you own."),
            ("gem", "Shops and products", "Products or merchandise, where they fit your brand."),
            ("globe", "Additional platforms", "Other creator platforms that suit your audience."),
            ("handshake", "Collaboration opportunities", "Brand and creator opportunities, assessed for fit and safety."),
        ],
        "outcomes": [
            "Income that doesn't depend on a single platform",
            "New streams that fit your brand and boundaries",
            "A plan for growth that's built to last",
            "Opportunities checked carefully before you say yes",
        ],
        "steps": [
            ("Assess", "We look at your audience and which options suit your brand."),
            ("Choose", "You decide which streams to try. Nothing is added without your agreement."),
            ("Build", "We help set them up and connect them to the rest of your plan."),
        ],
        "faqs": [
            ("Do I have to add other platforms?", "No. Diversification is optional and only where it makes sense for you."),
            ("Who owns the new channels?", "You do, just like your OnlyFans page."),
            ("Will this take time away from my main page?", "It's planned alongside your main page so the core of your business stays strong."),
        ],
        "related": ["marketing", "superfan-community", "strategy-sessions"],
    },
    {
        "key": "dmca-protection", "file": "onlyfans-dmca-protection.html", "audience": "creator",
        "name": "DMCA & content protection", "icon": "shield-alt", "img": "hero-tl",
        "title": "OnlyFans DMCA & Content Protection | Leak Takedowns | OuraNoir",
        "description": "Protect your OnlyFans content and income: leak monitoring, takedown requests and discreet handling of your personal data by an NDA-bound in-house team.",
        "h1": "Your content and identity, <em>protected.</em>",
        "lead": "Leaked content costs creators money and peace of mind. We monitor for leaks, act on them and handle your personal information with care, so your work stays yours.",
        "chip": ("Leak monitoring", "NDA-bound in-house team"),
        "intro_h2": "Protection that's part of <span class=\"text-primary\">the job, not an extra.</span>",
        "intro": "Your safety is taken seriously from day one. Content protection covers two things: finding and acting on leaks of your content, and keeping your identity and personal data private within our team.",
        "included": [
            ("search", "Leak monitoring", "We look for your content where it shouldn't be."),
            ("file-signature", "Takedown requests", "Copyright (DMCA) takedown requests sent when leaks are found."),
            ("user-secret", "Privacy and anonymity", "Care taken with your real name, location and personal details."),
            ("lock", "Secure data handling", "ID and personal data handled discreetly by an NDA-bound team."),
        ],
        "outcomes": [
            "Leaks found and acted on",
            "Your personal data kept within our in-house team",
            "Less worry, more focus on creating",
            "Your income better protected",
        ],
        "steps": [
            ("Secure", "We agree how your personal information is handled and who can see it."),
            ("Monitor", "We watch for your content appearing where it shouldn't."),
            ("Act", "We send takedown requests and keep you informed."),
        ],
        "faqs": [
            ("Can you guarantee leaks are removed?", "No one can honestly guarantee that, as removal depends on the site involved. What we can promise is that we look, act and keep you updated."),
            ("Who sees my ID and personal details?", "Only the members of our in-house team who need to, all working under an NDA."),
            ("Is protection included or extra?", "We'll explain exactly what's included for your page on your intro call and in your written agreement."),
        ],
        "related": ["account-management", "revenue-diversification", "chatting"],
    },
    {
        "key": "white-label", "file": "white-label-agency-services.html", "audience": "agency",
        "name": "White-label services for agencies", "icon": "handshake", "img": "page-agencies",
        "title": "White-Label OnlyFans Chatting, Marketing & Traffic for Agencies | OuraNoir",
        "description": "For agencies only: white-label OnlyFans chatting, marketing and traffic delivered under your brand by OuraNoir's in-house team of 70+.",
        "h1": "Your brand. <em>Our team behind it.</em>",
        "lead": "For OnlyFans agencies only. We run chatting, marketing and traffic for your creators under your brand, with the same in-house team that runs our own creators' pages.",
        "chip": ("For agencies only", "Delivered under your brand"),
        "intro_h2": "Scale without <span class=\"text-primary\">hiring a new department.</span>",
        "intro": "Growing an agency means more conversations, more promotion and more people to manage. Our white-label service lets you add capacity without building it yourself. Your creators deal with you; our team does the work in the background.",
        "included": [
            ("comments", "White-label chatting", "Fan conversations for your creators, in their voice and to your standards."),
            ("bullhorn", "White-label marketing", "Social media and brand marketing for your roster, delivered under your name."),
            ("chart-line", "White-label traffic", "Promotion and subscriber growth for your creators."),
            ("user-secret", "Fully discreet", "We stay behind your brand. Your creators remain your clients."),
        ],
        "outcomes": [
            "More capacity without more hiring",
            "The same in-house team that runs our own roster",
            "Your brand front and centre with your creators",
            "Start small, then scale across your roster",
        ],
        "steps": [
            ("Discovery call", "We learn about your agency, your creators and what you need."),
            ("Pilot", "We start with one creator or one service."),
            ("Scale", "Once you're happy, we roll out across your roster."),
        ],
        "faqs": [
            ("Is this available to creators?", "No. White-label services are for agencies only. Creators can apply for management directly."),
            ("Will our creators know you're involved?", "We work under your brand. How you present the service to your creators is your decision."),
            ("How are terms agreed?", "Scope and commercial terms are agreed in writing after a discovery call."),
        ],
        "related": [],
    },
]

BY_KEY = {s["key"]: s for s in SERVICES}
CREATOR_SERVICES = [s for s in SERVICES if s["audience"] == "creator"]


def render(s: dict) -> str:
    """Page body for one service page (tokens such as {{img:..}} and {{cta:..}} are filled in by build_pages.py)."""
    agency = s["audience"] == "agency"
    eyebrow = "For agencies only" if agency else "Services &middot; For creators"
    primary = ('<a href="agencies.html#enquiry" class="btn btn-primary rounded-pill py-3 px-4 px-md-5 me-3 mb-3">Book A Discovery Call <i class="fas fa-arrow-right ps-2"></i></a>'
               if agency else
               '<a href="apply/" class="btn btn-primary rounded-pill py-3 px-4 px-md-5 me-3 mb-3">Start Your Application <i class="fas fa-arrow-right ps-2"></i></a>')
    secondary = ('<a href="agencies.html" class="btn btn-outline-dark rounded-pill py-3 px-4 px-md-5 mb-3">Agency Services</a>'
                 if agency else
                 '<a href="service.html" class="btn btn-outline-dark rounded-pill py-3 px-4 px-md-5 mb-3">All Services</a>')
    strong, small = s["chip"]
    included = "\n".join(
        f'                    <div class="svc-card reveal"><span class="svc-card-icon"><i class="fas fa-{icon}"></i></span><h3 class="h5">{t}</h3><p>{d}</p></div>'
        for icon, t, d in s["included"])
    outcomes = "\n".join(f'                            <li><i class="fas fa-check"></i>{o}</li>' for o in s["outcomes"])
    steps = "\n".join(
        f'                            <li><span>{i}</span><div><strong>{t}</strong>{d}</div></li>'
        for i, (t, d) in enumerate(s["steps"], 1))
    faqs = "\n".join(
        f'                            <details class="faq-item"{" open" if i == 0 else ""}>\n'
        f'                                <summary>{q}</summary>\n'
        f'                                <div class="faq-body">{a}</div>\n'
        f'                            </details>'
        for i, (q, a) in enumerate(s["faqs"]))
    related = ""
    if s["related"]:
        links = "\n".join(
            f'                    <a class="svc-related-link" href="{BY_KEY[k]["file"]}"><i class="fas fa-{BY_KEY[k]["icon"]}"></i><span>{BY_KEY[k]["name"]}</span><i class="fas fa-arrow-right"></i></a>'
            for k in s["related"])
        related = f"""
        <!-- Related services -->
        <section class="container-fluid pb-6" aria-labelledby="related-title">
            <div class="container">
                <h2 id="related-title" class="h4 text-center mb-4">Works well with</h2>
                <div class="svc-related">
{links}
                </div>
                <p class="text-center mt-4 mb-0"><a href="service.html">See all services</a></p>
            </div>
        </section>
"""
    agency_note = ""
    if not agency:
        agency_note = """
        <div class="container pb-5">
            <p class="svc-agency-note"><i class="fas fa-building"></i>Running an agency? We also offer <a href="white-label-agency-services.html">white-label chatting, marketing and traffic</a> for agencies only.</p>
        </div>
"""
    return f"""        <!-- Service Hero Start -->
        <section class="page-hero" aria-labelledby="page-title">
            <div class="container">
                <nav class="svc-breadcrumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><a href="{"agencies.html" if agency else "service.html"}">{"For agencies" if agency else "Services"}</a><span aria-hidden="true">/</span><span aria-current="page">{s["name"]}</span></nav>
                <div class="row g-5 align-items-center">
                    <div class="col-lg-6">
                        <p class="hero-eyebrow">{eyebrow}</p>
                        <h1 id="page-title" class="page-hero-title">{s["h1"]}</h1>
                        <p class="hero-lead">{s["lead"]}</p>
                        <div class="hero-actions">
                            {primary}
                            {secondary}
                        </div>
                    </div>
                    <div class="col-lg-6">
                        <div class="page-hero-media">
                            {{{{img:{s["img"]}:page-hero-img svc-hero-img:eager}}}}
                            <div class="page-hero-chip">
                                <i class="fas fa-{s["icon"]}"></i>
                                <span><strong>{strong}</strong>{small}</span>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
        <!-- Service Hero End -->


        <!-- What's included -->
        <section class="container-fluid py-6" aria-labelledby="included-title">
            <div class="container">
                <div class="section-intro text-center reveal">
                    <p class="section-eyebrow">What's included</p>
                    <h2 id="included-title" class="display-5 mb-3">{s["intro_h2"]}</h2>
                    <p class="section-lead mx-auto">{s["intro"]}</p>
                </div>
                <div class="svc-grid">
{included}
                </div>
            </div>
        </section>


        <!-- Outcomes + approach -->
        <section class="container-fluid py-6 bg-light" aria-labelledby="outcomes-title">
            <div class="container">
                <div class="row g-5">
                    <div class="col-lg-6 reveal">
                        <p class="section-eyebrow">{"What this means for your agency" if agency else "What this means for you"}</p>
                        <h2 id="outcomes-title" class="h2 mb-4">The difference <span class="text-primary">you'll notice.</span></h2>
                        <ul class="svc-outcomes">
{outcomes}
                        </ul>
                    </div>
                    <div class="col-lg-6 reveal">
                        <p class="section-eyebrow">How it works</p>
                        <h2 class="h2 mb-4">Simple, <span class="text-primary">and agreed with you.</span></h2>
                        <ol class="svc-steps">
{steps}
                        </ol>
                    </div>
                </div>
            </div>
        </section>


        <!-- FAQ -->
        <section class="container-fluid py-6" aria-labelledby="faq-title">
            <div class="container">
                <div class="section-intro text-center reveal">
                    <p class="section-eyebrow">Questions</p>
                    <h2 id="faq-title" class="display-6 mb-5">{s["name"]}: <span class="text-primary">straight answers.</span></h2>
                </div>
                <div class="row justify-content-center">
                    <div class="col-lg-9 reveal">
                        <div class="faq-list">
{faqs}
                        </div>
                    </div>
                </div>
            </div>
        </section>
{related}{agency_note}
        {{{{cta:{"agencylink" if agency else "creator"}}}}}
"""


def jsonld(s: dict, site_url: str) -> list[dict]:
    url = f"{site_url}/{s['file']}"
    service = {
        "@context": "https://schema.org", "@type": "Service",
        "name": s["name"], "serviceType": s["name"], "description": s["description"], "url": url,
        "provider": {"@type": "Organization", "name": "OuraNoir", "url": f"{site_url}/"},
        "audience": {"@type": "Audience", "audienceType": "OnlyFans agencies" if s["audience"] == "agency" else "OnlyFans creators"},
    }
    faq = {
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in s["faqs"]],
    }
    crumbs = {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": f"{site_url}/"},
            {"@type": "ListItem", "position": 2, "name": "For agencies" if s["audience"] == "agency" else "Services",
             "item": f"{site_url}/{'agencies.html' if s['audience'] == 'agency' else 'service.html'}"},
            {"@type": "ListItem", "position": 3, "name": s["name"], "item": url},
        ],
    }
    return [service, faq, crumbs]

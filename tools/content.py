"""
SYNTHWORKS — site content.

Everything the generator (tools/build.py) writes comes from here:
services, packages, case studies, the project index, FAQ, team,
testimonials and the enquiry form options.

Edit this file, then run:   python tools/build.py

Rules we keep (from the website audit):
- Only list services the team actually delivers.
- Never publish a testimonial, logo, metric or price we can't back up.
  Empty lists simply hide their section.
"""

SITE = {
    'name': 'Synthworks',
    'url': 'https://synthworks.ddns.net',       # no trailing slash (the canonical domain Google indexes)
    'brand_line': 'Impossible to ignore.',
    'asset_v': '126',                              # bump after changing styles.css or js/main.js
    # Google Search Console: paste the content="..." value of the HTML-tag verification here
    'gsc_verification': '',                       # Google Search Console > HTML tag > the content="..." value
    'bing_verification': '',                      # Bing Webmaster Tools > HTML meta tag > the content="..." value
    'updated': '2026-12-11',                       # sitemap <lastmod>; set to the date you deploy
    'city': 'Surat', 'region': 'Gujarat', 'country': 'IN',
    # Vercel Web Analytics: enable it in the Vercel dashboard (Project -> Analytics), then set True
    'vercel_analytics': False,
}

CONTACT = {
    'email': 'synthworks1303@gmail.com',
    'phones': [('+919426733661', '+91 94267 33661'), ('+919898062917', '+91 98980 62917')],
    # the WhatsApp number enquiries go to (digits only, with country code)
    'whatsapp': '919426733661',
    'github': 'https://github.com/rajputrudra494-svg',
}

# ------------------------------------------------------------------
# ENQUIRY FORM
# The form works without a backend: on submit it shows a confirmation and
# hands the enquiry to WhatsApp or email, already written out.
# To receive submissions directly in your inbox instead, create a free
# access key at https://web3forms.com (or a Formspree form) and fill these in.
# ------------------------------------------------------------------
FORM = {
    'endpoint': '',      # e.g. 'https://api.web3forms.com/submit'  or  'https://formspree.io/f/xxxxxxx'
    'access_key': '',    # Web3Forms access key (leave empty for Formspree)
}

# the "project type" choice on the enquiry form (replaces the old budget ranges)
ENGAGEMENTS = [
    ('One-time project', 'One-time project', 'A website, brand, campaign or video with a clear finish line.'),
    ('Monthly plan', 'Monthly plan', 'Ongoing SEO, ads, creatives or website care, billed monthly.'),
    ('Not sure yet', 'Not sure yet', 'Tell us the goal and we will recommend the right setup.'),
]

# the three ways services are grouped on the home page and /services/
SERVICE_GROUPS = {
    'build': ('Build', 'The website and the systems behind it'),
    'grow': ('Grow', 'Getting found and getting chosen'),
    'create': ('Create', 'The brand, the visuals and the content'),
}

# ------------------------------------------------------------------
# SERVICES — one page each at /services/<slug>/
# icon: a symbol id from the sprite in build.py
# fill: card colour (frost, ice, sky, slate, steel, teal, deep)
# cases: case-study slugs shown as related work
# ------------------------------------------------------------------
SERVICES = [
    {
        'slug': 'website-development',
        'group': 'build',
        'glance_time': '2 to 5 weeks to launch',
        'name': 'Website Development',
        'icon': 'i-web',
        'fill': 'frost',
        'short': 'Custom websites that load fast, work on every phone and turn visitors into calls, bookings and orders.',
        'for_short': 'Cafés, restaurants, local services and brands',
        'title': 'Website Design & Development in Surat | Synthworks',
        'description': 'Custom website design and development in Surat for cafés, restaurants and local brands. Mobile-first, fast, built from scratch, with a fixed quote.',
        'h1': 'Custom website development for growing businesses',
        'lede': 'A website built around your business, not a template: fast on every phone, easy to find, and clear about what visitors should do next: call, book, order or enquire.',
        'problem_title': 'Your website is often the first thing customers judge you by',
        'problem': [
            'Before people visit, call or order, they look you up. If your site is slow, hard to use on a phone, or looks like every other template, they move on to the next result, often a competitor.',
            'A good business website answers the questions customers actually have (what you offer, prices, where you are, when you are open) and makes the next step obvious.',
        ],
        'for': [
            'Cafés, restaurants, bakeries and food brands that need menus, bookings and directions',
            'Local service businesses that want more calls and enquiries',
            'Product and D2C brands launching or relaunching online',
            'Anyone replacing an outdated, slow or template-built site',
        ],
        'deliverables': [
            ('Custom design', 'Designed from scratch around your brand and customers. No themes, no templates.'),
            ('Mobile-first build', 'Built and tested on phones, tablets and desktops. Most of your visitors are on a phone.'),
            ('Fast loading', 'Compressed images and clean, hand-written code so pages open quickly.'),
            ('Ways to get in touch', 'Enquiry form, click-to-call, WhatsApp and maps wherever they help.'),
            ('Your key pages', 'Menus, services, products, gallery, about and contact, planned around what you sell.'),
            ('On-page SEO basics', 'Unique page titles, meta descriptions, headings, image alt text and an XML sitemap.'),
            ('Launch', 'Domain connection, hosting setup and a final check of every link and form.'),
            ('Handover', 'A walkthrough of your new site and what to do next.'),
        ],
        'cases': ['maybac-cafe', 'ks-antarvan', 'the-cakesmith', 'greenlands'],
        'timeline': [
            ('Free consultation', 'Day 1'),
            ('Plan, pages and quote', 'Week 1'),
            ('Design direction', 'Weeks 1 to 2'),
            ('Build and your review', 'Weeks 2 to 4'),
            ('Launch and handover', 'Weeks 3 to 5'),
        ],
        'timeline_note': 'Most small-business websites take 2 to 5 weeks from an approved plan to launch. Larger sites with many pages, bookings or ordering take longer. Your exact dates are written into your quote.',
        'pricing': 'Every website is quoted on its scope: the number of pages, features such as bookings or online menus, and how much content we create for you. You get a fixed, written quote before any work starts, no surprises later.',
        'faq': [
            ('Do I need to provide the text and photos?', 'If you have them, great. If not, tell us in the consultation and we can write the copy and plan the photos with you, and we include that in the quote.'),
            ('Can I update the website myself?', 'Most of our sites are hand-coded for speed, so updates are usually handled through our Website Maintenance service. If you need to edit pages yourself often, tell us at the start and we will plan the site for it.'),
            ('Do you handle the domain and hosting?', 'Yes. We connect your domain, set up hosting and make sure everything works before launch. Domain and any paid hosting fees are billed at cost, separately from our fee.'),
        ],
        'related': ['seo', 'website-maintenance', 'branding'],
    },
    {
        'slug': 'seo',
        'group': 'grow',
        'glance_time': 'Audit in 1 to 2 weeks, then monthly',
        'name': 'Search Engine Optimisation (SEO)',
        'short_name': 'SEO',
        'icon': 'i-search',
        'fill': 'ice',
        'short': 'Technical fixes, on-page optimisation and local search work so the right customers find you on Google.',
        'for_short': 'Local businesses that want more searches and calls',
        'title': 'SEO Services in Surat for Local Businesses | Synthworks',
        'description': 'SEO audits, on-page and technical SEO and Google Search Console setup for local businesses in Surat and across India. Honest reporting.',
        'h1': 'SEO that helps local customers find you',
        'lede': 'We fix what stops search engines from understanding your site, optimise the pages that should bring you customers, and report on what changes, in plain language.',
        'problem_title': 'A great website nobody finds does not win business',
        'problem': [
            'People search for things like “cake shop near me” or “landscaping company in Mumbai” every day. If your pages are not set up to answer those searches, the clicks go to someone else.',
            'Often the problem is technical (missing page titles, slow pages, pages Google has not indexed) or simply that the site never says clearly what you do and where.',
        ],
        'for': [
            'Local businesses that want more searches, calls and visits',
            'Businesses with a website that gets very little traffic',
            'New websites that need the right foundations from day one',
            'Anyone who wants to understand what their site is doing on Google',
        ],
        'deliverables': [
            ('SEO audit', 'A clear report of technical, on-page and local search issues, ranked by impact.'),
            ('On-page optimisation', 'Page titles, meta descriptions, headings, internal links and image alt text for your key pages.'),
            ('Technical SEO', 'Speed, mobile usability, indexing, XML sitemap, robots.txt and structured data.'),
            ('Google Search Console', 'Set up or reviewed, sitemap submitted, indexing issues checked.'),
            ('Search-intent research', 'The questions and searches your customers actually use, mapped to the right pages.'),
            ('Reporting', 'An agreed monthly report on clicks, searches and the work done, if you choose ongoing SEO.'),
        ],
        'cases': ['greenlands', 'the-cakesmith'],
        'timeline': [
            ('Audit', 'Weeks 1 to 2'),
            ('Priority fixes', 'Weeks 2 to 4'),
            ('On-page optimisation', 'Weeks 3 to 6'),
            ('Ongoing work and reports', 'Monthly'),
        ],
        'timeline_note': 'Technical fixes can be done in weeks, but search results build over months. Anyone who guarantees a #1 ranking is guessing. We report on real numbers instead.',
        'pricing': 'An SEO audit and set-up is quoted as a one-time project. Ongoing SEO is a monthly fee based on the number of pages and the work agreed. Both are confirmed in writing before we start.',
        'faq': [
            ('How long does SEO take to work?', 'Technical fixes show up in Search Console within weeks. Real growth in search traffic usually takes several months, depending on your competition and your site.'),
            ('Can you guarantee a first-page ranking?', 'No, and nobody honestly can: search engines decide rankings. We can guarantee the work we agree to do, and we show you the results every month.'),
            ('Do I need a new website for SEO?', 'Not always. We start with an audit of your current site. If it can be fixed, we fix it; if it is holding you back, we will tell you why.'),
        ],
        'related': ['website-development', 'website-maintenance', 'meta-ads'],
    },
    {
        'slug': 'meta-ads',
        'group': 'grow',
        'glance_time': 'Live in 1 to 2 weeks, then monthly',
        'name': 'Meta Ads Management',
        'icon': 'i-ads',
        'fill': 'sky',
        'short': 'Facebook and Instagram campaigns planned, built and tracked, so you know which ads bring customers.',
        'for_short': 'Restaurants, cafés and brands promoting offers',
        'title': 'Facebook & Instagram Ads Management in Surat | Synthworks',
        'description': 'Facebook and Instagram ad campaigns: strategy, creatives, setup, tracking and monthly optimisation. Ad spend kept separate from our management fee.',
        'h1': 'Meta ads management for Facebook and Instagram',
        'lede': 'Campaigns built around one clear goal (enquiries, bookings, messages or sales) with creatives, targeting and tracking set up properly, and reported on every month.',
        'problem_title': 'Boosting posts is not an advertising plan',
        'problem': [
            'Boosted posts reach people, but rarely the right people, and without tracking you cannot tell which spend brought in customers.',
            'A managed campaign starts from your goal, tests audiences and creatives, and moves budget towards what works.',
        ],
        'for': [
            'Cafés and restaurants promoting offers, events and new menus',
            'Brands launching a product or collection',
            'Businesses that want more WhatsApp messages, calls or enquiries',
            'Anyone already running ads who is not sure they are working',
        ],
        'deliverables': [
            ('Campaign strategy', 'Goal, audience and budget plan agreed before anything goes live.'),
            ('Ad creatives', 'Static and short-video ads made by our design and video team.'),
            ('Campaign setup', 'Campaigns, ad sets and audiences built in Meta Ads Manager.'),
            ('Tracking', 'Meta Pixel and conversion events set up with your website, where possible.'),
            ('Optimisation', 'Regular checks on spend, audiences and creatives.'),
            ('Monthly report', 'What was spent, what it brought in, and what we change next.'),
        ],
        'cases': ['maybac-cafe', 'ks-antarvan'],
        'cases_note': 'Ads need somewhere good to land. These are websites we built that campaigns can send customers to.',
        'timeline': [
            ('Strategy and creatives', 'Week 1'),
            ('Setup and tracking', 'Weeks 1 to 2'),
            ('Learning and testing', 'Weeks 2 to 4'),
            ('Optimise and report', 'Monthly'),
        ],
        'timeline_note': 'New campaigns need a few weeks of data before they settle. We agree the goal and how we measure it before launch.',
        'pricing': 'Our management fee is a monthly amount based on the number of campaigns and creatives. Your advertising budget is paid directly to Meta and is always separate from our fee, unless we agree otherwise in writing.',
        'faq': [
            ('How much should I spend on ads?', 'It depends on your goal and market. We recommend a test budget during the consultation, and only suggest increasing it once the numbers justify it.'),
            ('Is the ad spend included in your fee?', 'No. Ad spend goes directly to Meta from your account. Our fee covers strategy, creatives, management and reporting.'),
            ('Do you make the ads?', 'Yes, creatives come from our graphic design and video team, sized for Facebook and Instagram placements.'),
        ],
        'related': ['graphic-design', 'video-production', 'website-development'],
    },
    {
        'slug': 'graphic-design',
        'group': 'create',
        'glance_time': 'First designs within a week',
        'name': 'Graphic Design & Social Media Creatives',
        'short_name': 'Graphic Design',
        'icon': 'i-design',
        'fill': 'slate',
        'short': 'Social posts, menus, banners and print that look like one brand, delivered on a schedule you can plan around.',
        'for_short': 'Businesses posting regularly on social media',
        'title': 'Graphic Design & Social Media Creatives in Surat | Synthworks',
        'description': 'Social media posts, stories, banners, menus and print design that stay on-brand. One-off projects or monthly creative support with agreed deliverables.',
        'h1': 'Graphic design and social media creatives',
        'lede': 'Posts, stories, banners, menus and print that look like they come from the same brand, designed in batches, on a schedule you can plan your marketing around.',
        'problem_title': 'Inconsistent visuals make a business look smaller than it is',
        'problem': [
            'When every post looks different (different fonts, colours and styles) customers do not recognise you in their feed, and your brand feels less established.',
            'A consistent set of designs, made in advance, saves you last-minute scrambles before every offer or festival.',
        ],
        'for': [
            'Businesses that post on Instagram and Facebook every week',
            'Cafés and restaurants that need menus, offers and event posters',
            'Brands preparing a launch or campaign',
            'Teams that want ready-made templates for quick updates',
        ],
        'deliverables': [
            ('Social media posts', 'Feed posts, carousels and stories sized for each platform.'),
            ('Banners and ads', 'Website banners, ad creatives and cover images.'),
            ('Menus', 'Dine-in, takeaway and digital menus that are easy to read.'),
            ('Print', 'Flyers, posters, standees, business cards and packaging labels.'),
            ('Brand templates', 'Editable templates so small updates do not need a designer.'),
            ('Source files', 'Final files in the formats you need, ready to post or print.'),
        ],
        'cases': ['the-cakesmith', 'maybac-cafe'],
        'cases_note': 'Websites where design consistency carries the brand from screen to screen.',
        'timeline': [
            ('Brief and references', 'Days 1 to 2'),
            ('First designs', 'Within a week'),
            ('Revisions', 'Agreed rounds'),
            ('Monthly calendar', 'Ongoing'),
        ],
        'timeline_note': 'One-off designs usually take a few days. Monthly creative support follows a content calendar agreed at the start of each month.',
        'pricing': 'One-off designs are quoted per item or per set. Monthly creative support is a fixed number of designs each month with a defined number of revision rounds, so you always know what is included.',
        'faq': [
            ('How many revisions do I get?', 'The number of revision rounds is written into your quote or monthly plan before we start. Extra changes beyond that are quoted first.'),
            ('Will I get the source files?', 'Yes, you get final files ready to use. Editable templates are included where agreed.'),
            ('Can you design to my existing brand?', 'Yes. Share your logo, colours and fonts and we will design to them. If you do not have a brand yet, see Branding.'),
        ],
        'related': ['branding', 'video-production', 'meta-ads'],
    },
    {
        'slug': 'branding',
        'group': 'create',
        'glance_time': '3 to 4 weeks',
        'name': 'Branding',
        'icon': 'i-brand',
        'fill': 'deep',
        'short': 'Logo, colours, type and brand guidelines that make your business recognisable everywhere it shows up.',
        'for_short': 'New businesses and brands ready for a refresh',
        'title': 'Branding & Logo Design in Surat | Synthworks',
        'description': 'Logo design, brand strategy, colour palette, typography and brand guidelines for new and growing businesses. Built to work on screen, print and signage.',
        'h1': 'Branding and logo design that people remember',
        'lede': 'A brand identity built on what makes your business different: a logo, colours, type and guidelines that work on your website, your packaging and your shopfront.',
        'problem_title': 'A logo alone is not a brand',
        'problem': [
            'Many businesses have a logo but no system around it, so every menu, post and sign looks a little different. Customers notice, even if they cannot say why.',
            'A clear identity makes every piece of marketing faster to produce and easier to recognise.',
        ],
        'for': [
            'New businesses getting ready to launch',
            'Established businesses whose look no longer fits',
            'Cafés, restaurants and product brands planning signage or packaging',
            'Anyone who needs consistent visuals across many touchpoints',
        ],
        'deliverables': [
            ('Brand direction', 'Positioning, personality and the look and feel, agreed before design starts.'),
            ('Logo design', 'A primary logo, alternative versions and an icon for small sizes.'),
            ('Colour and type', 'A colour palette and font pairing that works on screen and in print.'),
            ('Brand guidelines', 'A short guide showing how to use everything correctly.'),
            ('Starter kit', 'Social profile images, business card and letterhead designs.'),
            ('Final files', 'Every logo version in the formats printers, sign-makers and web developers need.'),
        ],
        'cases': ['maybac-cafe', 'ks-antarvan'],
        'cases_note': 'Websites where a strong brand personality leads the design.',
        'timeline': [
            ('Discovery', 'Week 1'),
            ('Concepts', 'Week 2'),
            ('Refinement', 'Weeks 2 to 3'),
            ('Guidelines and files', 'Weeks 3 to 4'),
        ],
        'timeline_note': 'A full identity usually takes 3 to 4 weeks. Your exact dates and the number of concepts and revision rounds are written into your quote.',
        'pricing': 'Branding is quoted per project. A logo refresh costs less than a complete identity with guidelines and a starter kit. We will recommend the right scope for your stage during the consultation.',
        'faq': [
            ('How many logo concepts will I see?', 'The number of initial concepts and revision rounds is agreed in your quote before we start.'),
            ('Do I own the final logo?', 'Yes. Once the project is paid, the final logo and brand files are yours.'),
            ('Can you refresh my existing logo instead of starting over?', 'Yes. Often a refresh keeps the recognition you have built while fixing what is not working.'),
        ],
        'related': ['graphic-design', 'website-development', 'video-production'],
    },
    {
        'slug': 'video-production',
        'group': 'create',
        'glance_time': 'First edit within a few days',
        'name': 'Video Production',
        'icon': 'i-video',
        'fill': 'steel',
        'short': 'Reels, promos and motion graphics edited to stop the scroll and tell your story in seconds.',
        'for_short': 'Brands that need reels, promos and ads',
        'title': 'Video Editing, Reels & Motion Graphics in Surat | Synthworks',
        'description': 'Video editing, Instagram reels, promo videos and motion graphics for businesses. Clear briefs, agreed revisions and files ready for every platform.',
        'h1': 'Video editing, reels and motion graphics',
        'lede': 'Short, sharp videos for social media, ads and your website: edited, captioned and sized for every platform, with a clear brief before we start.',
        'problem_title': 'People scroll past video that takes too long to get to the point',
        'problem': [
            'Video is where attention is, but raw footage rarely works on its own. The first few seconds decide whether anyone keeps watching.',
            'Good editing, captions and motion graphics turn the footage you already have into content people watch to the end.',
        ],
        'for': [
            'Cafés and restaurants that want reels of food, spaces and events',
            'Brands that need product and promo videos',
            'Businesses running video ads on Instagram and Facebook',
            'Teams with footage but no time to edit it',
        ],
        'deliverables': [
            ('Reels and shorts', 'Vertical videos edited for Instagram, Facebook and YouTube Shorts.'),
            ('Promo videos', 'Longer edits for launches, websites and presentations.'),
            ('Motion graphics', 'Animated text, logos and graphics that explain and brand your videos.'),
            ('Captions', 'On-screen captions, because most people watch with the sound off.'),
            ('Ad versions', 'Cut-downs and sizes ready for paid campaigns.'),
            ('Thumbnails and covers', 'Cover frames that match your brand.'),
        ],
        'cases': ['maybac-cafe', 'the-cakesmith'],
        'cases_note': 'Websites with motion and interactive moments built in.',
        'timeline': [
            ('Brief and footage', 'Day 1'),
            ('First edit', 'Within a few days'),
            ('Revisions', 'Agreed rounds'),
            ('Final files', 'All sizes delivered'),
        ],
        'timeline_note': 'Turnaround depends on the length and number of videos. We confirm delivery dates with every brief.',
        'pricing': 'Videos are quoted per video or as a monthly batch, depending on length, motion graphics and the number of versions. Revision rounds are agreed upfront.',
        'faq': [
            ('Can you work with footage shot on a phone?', 'Yes. Modern phone footage edits well, and we will tell you how to shoot it for the best result.'),
            ('Do you add music?', 'Yes, using properly licensed music or platform audio, so your videos are not muted or taken down.'),
            ('Which formats do I get?', 'Whatever you need: usually vertical for reels and stories, square or landscape for feeds, ads and your website.'),
        ],
        'related': ['graphic-design', 'meta-ads', 'branding'],
    },
    {
        'slug': 'ai-automation',
        'group': 'build',
        'glance_time': 'Days to a few weeks',
        'name': 'AI Automation',
        'icon': 'i-ai',
        'fill': 'teal',
        'short': 'n8n workflows, AI agents and integrations that take repetitive admin off your team.',
        'for_short': 'Teams losing hours to manual, repetitive work',
        'title': 'AI Automation & n8n Workflows for Businesses | Synthworks',
        'description': 'Business automation with n8n, AI agents and custom integrations: lead capture, auto-replies, reports and data entry handled automatically.',
        'h1': 'AI automation that gives your team hours back',
        'lede': 'We connect the tools you already use and automate the repetitive work between them (enquiries, follow-ups, data entry and reports) using n8n, AI agents and custom integrations.',
        'problem_title': 'Copying data between apps is not a good use of anyone’s day',
        'problem': [
            'Enquiries arrive by form, WhatsApp and email; someone copies them into a sheet, someone else follows up, or forgets to. Every manual step is a place a lead can slip through.',
            'Automation handles those steps the same way every time, so your team can spend its time on customers.',
        ],
        'for': [
            'Businesses that receive enquiries from several channels',
            'Teams that re-type the same data into different tools',
            'Owners who want daily or weekly reports without building them by hand',
            'Anyone curious how AI can help without replacing the human touch',
        ],
        'deliverables': [
            ('Workflow audit', 'We map your current process and find the steps worth automating.'),
            ('n8n workflows', 'Reliable automations that connect forms, sheets, email, CRMs and more.'),
            ('AI agents', 'AI that drafts replies, sorts enquiries or summarises information, with a human in the loop where it matters.'),
            ('Integrations', 'Custom connections between tools that do not talk to each other.'),
            ('Testing and handover', 'Every workflow tested with real examples and documented.'),
            ('Support', 'Monitoring and fixes if a connected tool changes.'),
        ],
        'cases': ['greenlands', 'the-cakesmith'],
        'cases_note': 'Websites with booking and order flows: the kind of front door automation plugs into.',
        'timeline': [
            ('Process mapping', 'Week 1'),
            ('Build', 'Weeks 1 to 3'),
            ('Testing with real data', 'Weeks 2 to 4'),
            ('Handover and support', 'Ongoing'),
        ],
        'timeline_note': 'A single workflow can be live within days. Larger systems with several tools take a few weeks. We agree the scope and dates before starting.',
        'pricing': 'Automations are quoted per workflow or per project. Any software subscriptions (for example n8n hosting or AI usage) are billed at cost and shown separately in your quote.',
        'faq': [
            ('Which tools can you connect?', 'Most tools with an API or webhook: Google Sheets, Gmail, forms, CRMs, WhatsApp Business and many more. Tell us what you use and we will confirm.'),
            ('Is my data safe?', 'We only connect what the workflow needs, use your own accounts where possible, and document every connection we create.'),
            ('Will AI reply to my customers on its own?', 'Only if you want it to. Most clients prefer AI to draft or sort, with a person approving anything that goes out.'),
        ],
        'related': ['website-development', 'website-maintenance', 'meta-ads'],
    },
    {
        'slug': 'website-maintenance',
        'group': 'build',
        'glance_time': 'Set up in 1 to 2 weeks, then monthly',
        'name': 'Website Maintenance',
        'icon': 'i-care',
        'fill': 'frost',
        'short': 'Updates, backups, security and content changes, so your site keeps working long after launch.',
        'for_short': 'Businesses that want their site looked after',
        'title': 'Website Maintenance & Support Plans in Surat | Synthworks',
        'description': 'Website maintenance and support: updates, security, backups, uptime checks, content changes and performance reviews, on a clear monthly plan.',
        'h1': 'Website maintenance and support after launch',
        'lede': 'Your website keeps working, stays secure and stays up to date, with content changes handled for you and a clear monthly plan, so nothing is left to chance.',
        'problem_title': 'Websites break quietly',
        'problem': [
            'Menus go out of date, forms stop sending, a plugin update breaks a page, and nobody notices until a customer mentions it, or does not.',
            'Regular maintenance catches problems early and keeps your site accurate, fast and secure.',
        ],
        'for': [
            'Businesses whose prices, menus or offers change often',
            'Owners who do not have time to look after their website',
            'Sites we built, and sites built by someone else',
            'Anyone who has had a form or page stop working without knowing',
        ],
        'deliverables': [
            ('Content updates', 'Menu, price, photo and text changes handled for you within the plan.'),
            ('Security and updates', 'Software, dependencies and security patches kept current.'),
            ('Backups', 'Regular backups so your site can be restored if something goes wrong.'),
            ('Uptime and form checks', 'We check that your site is online and your forms still deliver.'),
            ('Performance reviews', 'Speed and mobile checks, with fixes for anything that slips.'),
            ('Priority fixes', 'If something breaks, it goes to the front of our queue.'),
        ],
        'cases': ['ks-antarvan', 'maybac-cafe', 'greenlands'],
        'timeline': [
            ('Site review', 'Week 1'),
            ('Fixes and setup', 'Weeks 1 to 2'),
            ('Monthly care', 'Ongoing'),
        ],
        'timeline_note': 'We start with a one-time review of your site, fix anything urgent, then move to a monthly routine.',
        'pricing': 'Maintenance is a monthly plan based on your site’s size and how often it changes. The plan states how many content changes are included and how quickly we respond.',
        'faq': [
            ('Do you maintain websites you did not build?', 'Yes. We start with a review so we know exactly what we are looking after, and tell you about any risks we find.'),
            ('What happens if my site goes down?', 'Fixing it is our priority. Your plan states our response time, and we tell you what happened and what we changed.'),
            ('Can I cancel the plan?', 'Yes. Plans run monthly; the notice period is written into your agreement.'),
        ],
        'related': ['website-development', 'seo', 'ai-automation'],
    },
]

# ------------------------------------------------------------------
# PACKAGES — presented on the home page and /services/
# 'pick' is the value pre-selected in the enquiry form
# ------------------------------------------------------------------
PACKAGES = [
    {
        'letter': 'A', 'pick': 'package-website-launch', 'name': 'Website Launch', 'fill': 'frost', 'billing': 'One-time project', 'engagement': 'One-time project',
        'best_for': 'Businesses that need a new website, or a replacement for one that is not working.',
        'includes': ['Custom website design and development', 'Mobile-responsive on every device', 'Contact form, click-to-call and WhatsApp', 'Basic on-page SEO setup', 'Launch, domain connection and handover'],
        'excludes': ['Paid advertising', 'Ongoing SEO', 'Domain and hosting fees (billed at cost)'],
        'service': 'website-development',
    },
    {
        'letter': 'B', 'pick': 'package-search-visibility', 'name': 'Search Visibility', 'fill': 'ice', 'billing': 'Project + monthly',
        'best_for': 'Businesses with a website that customers are not finding on Google.',
        'includes': ['SEO audit', 'On-page optimisation', 'Technical SEO recommendations and fixes', 'Google Search Console setup', 'Agreed ongoing reporting and optimisation'],
        'excludes': ['Website redesign', 'Paid search or social ads', 'Content beyond the agreed pages'],
        'service': 'seo',
    },
    {
        'letter': 'C', 'pick': 'package-creative-support', 'name': 'Creative Support', 'fill': 'sky', 'billing': 'Monthly', 'engagement': 'Monthly plan',
        'best_for': 'Businesses that post on social media every week and want it to look consistent.',
        'includes': ['Monthly social media banners and creatives', 'An agreed number of design deliverables', 'Defined revision limits', 'A monthly content calendar'],
        'excludes': ['Video production (quoted separately)', 'Printing costs', 'Ad spend'],
        'service': 'graphic-design',
    },
    {
        'letter': 'D', 'pick': 'package-digital-growth', 'name': 'Digital Growth', 'fill': 'deep', 'billing': 'Monthly', 'engagement': 'Monthly plan',
        'best_for': 'Businesses ready to grow online month after month, with one team looking after it all.',
        'includes': ['Ongoing website improvements', 'Agreed SEO or Meta advertising services', 'Monthly performance review', 'Priority support'],
        'excludes': ['Advertising spend (paid directly to Meta or Google)', 'A brand-new website (see Website Launch)'],
        'service': 'seo',
    },
]

PACKAGES_NOTE = ('Every package is quoted after a free consultation, based on the actual workload and complexity. '
                 'Your quote lists exactly what is included and excluded. Advertising spend is always separate from '
                 'our management fee unless we agree otherwise in writing.')

# ------------------------------------------------------------------
# HOW WE WORK — milestones, revisions, delivery, after launch
# ------------------------------------------------------------------
EXPECTATIONS = [
    ('Milestones', 'Every project is split into milestones: plan, design, build, launch. You review and sign off each one before we move on.', 'frost'),
    ('Revisions', 'The number of revision rounds at each milestone is written into your quote. Anything beyond that is quoted before we do it.', 'ice'),
    ('Delivery', 'You get a written timeline with dates before work begins, and an update at every milestone. If anything changes, you hear it from us first.', 'slate'),
    ('After launch', 'Every website includes a support period after launch for fixes. After that, you can move to a monthly maintenance plan, or not.', 'deep'),
]

# ------------------------------------------------------------------
# CASE STUDIES — featured on the home page, one page each at /work/<slug>/
# Describe what was actually delivered. Add 'feedback' only with the
# client's permission, and 'results' only with verified numbers.
# ------------------------------------------------------------------
CASES = [
    {
        'slug': 'maybac-cafe',
        'title': 'Maybac',
        'img': 'maybac-cafe',
        'live': 'https://maybac-cafe.vercel.app/',
        'sector': 'Café & pâtisserie',
        'location': 'Vesu, Surat',
        'summary': 'A four-page website for a luxury café and pâtisserie, built around its signature dessert, the Sleeping Teddy.',
        'requirement': 'Maybac is a luxury café and pâtisserie on the third floor of International Wealth Centre, open until 1 AM. Being upstairs means passers-by cannot see in, so the website has to do that job: show the room, the food and the signature dessert, and make booking a table and finding the café easy.',
        'solution': 'We built a four-page website (Home, Menu, The Room and Visit) that leads with the Sleeping Teddy, which visitors can turn with a drag. The menu is laid out by kitchen, pâtisserie and bar with prices, and “Book a table”, directions and opening hours are one tap away on every page.',
        'built': [
            'Four pages: Home, Menu, The Room and Visit',
            'An interactive signature dessert visitors can turn with a drag',
            'Menu highlights with prices across kitchen, pâtisserie and bar',
            '“Book a table” in the header on every page',
            'Address, floor, opening hours and directions for an upstairs café',
            'Ratings from Google and Swiggy Dineout, labelled with their source',
            'Mobile-first layout and location-based page titles',
        ],
        'services': ['website-development', 'seo'],
    },
    {
        'slug': 'ks-antarvan',
        'title': "K's Antarvan",
        'img': 'ks-antarvan',
        'live': 'https://ks-antarvan.vercel.app/',
        'sector': 'Restaurant',
        'location': 'Vesu, Surat',
        'summary': 'A website for a pure-vegetarian glasshouse restaurant, with live opening status and one-tap table booking.',
        'requirement': 'K’s Antarvan is a glasshouse restaurant on Vesu Canal Road with two very different rooms and a menu that runs from the tandoor to the sushi counter. Diners needed to understand the place at a glance, see the menu, and know if it was open right now.',
        'solution': 'We built a site (Home, Menu, The Rooms and Visit) that opens on the glass roof in the rain and introduces both rooms. An “open now” status updates with the time of day, booking is a single tap to call, and the visit page covers directions, parking, hours and dietary options.',
        'built': [
            'Four pages: Home, Menu, The Rooms and Visit',
            'Live “open now” status based on opening hours',
            'One-tap table booking by phone, plus WhatsApp',
            'Both dining rooms presented side by side',
            'Dietary details: pure vegetarian, Jain and no onion or garlic on request',
            'Directions and parking information',
            'Mobile-first layout and location-based page titles',
        ],
        'services': ['website-development', 'seo'],
    },
    {
        'slug': 'the-cakesmith',
        'title': 'The Cakesmith',
        'img': 'the-cakesmith',
        'live': 'https://the-cakesmith-surat.vercel.app/',
        'sector': 'Bakery',
        'location': 'Vesu, Surat',
        'summary': 'A website for a designer, fully eggless cake studio that turns browsing into custom cake orders.',
        'requirement': 'The Cakesmith makes designer cakes to order. Nothing sits in a display fridge. Customers needed to see what is possible, understand how a custom order works, and get in touch easily, mostly on WhatsApp.',
        'solution': 'We built a site with a collection of sixteen designs, a dedicated Order page, and a clear four-step explanation of how a custom cake gets made. A 3D cake visitors can turn shows the craft, prices are shown honestly, and a WhatsApp button is always within reach.',
        'built': [
            'Collection, Order and Home pages',
            'An interactive 3D cake visitors can turn',
            'A four-step “how it is made” process, from brief to delivery',
            'Clear pricing for the signature cake',
            'An always-visible WhatsApp button for orders',
            'Google ratings and reviews, shown with their source',
            'Search-friendly page titles for designer and eggless cakes in Surat',
        ],
        'services': ['website-development', 'seo'],
    },
    {
        'slug': 'greenlands',
        'title': 'GreenLands',
        'img': 'greenlands',
        'live': 'https://greenlands-lac.vercel.app/',
        'sector': 'Landscaping services',
        'location': 'Mumbai',
        'summary': 'A multi-page website for a Mumbai landscaping firm founded in 1940, with a page for every service and online booking.',
        'requirement': 'GreenLands is a horticulture and landscaping firm with more than eighty years of history and ten different services, from landscape design to plants on hire. The site needed to present that heritage, explain every service clearly, and let homeowners book a gardener online.',
        'solution': 'We built a multi-page website with an individual page for each of the ten services, a projects section, store and blog pages, and a heritage timeline from 1940 to today. “Book My Mali”, the doorstep gardening service, has its own booking page with a clear starting price.',
        'built': [
            'Individual pages for ten services, grouped in a clear menu',
            'Projects, stores and blog sections',
            '“Book My Mali” booking page with a starting price',
            'A heritage timeline from 1940 to today',
            'Featured project with photos and a project film',
            'Service-based page titles for landscaping searches in Mumbai',
        ],
        'services': ['website-development', 'seo'],
    },
]

# ------------------------------------------------------------------
# PROJECT INDEX — every live site (the full list on the home page and /work/)
# img: file in assets/work/ (16:10 .webp, no extension)
# case: slug of a case study, if there is one
# group: cafe, food, sweet or brand (the filter chips)
# ------------------------------------------------------------------
WORK = [
    {'tag': 'Cafe', 'group': 'cafe', 'title': 'Engine Cafe', 'img': 'engine-cafe', 'live': 'https://engine-cafe.vercel.app/',
     'desc': 'A pure-veg garden cafe on VIP Road, Vesu: cold coffee, sizzlers and a lawn full of fairy lights, open till late.'},
    {'tag': 'Product', 'group': 'brand', 'title': 'Cup2Eat', 'img': 'cup2eat', 'live': 'https://cup2eat-self.vercel.app/',
     'desc': 'Crisp, baked edible cups in chocolate, vanilla and elaichi. Drink the chai, then eat the cup.'},
    {'tag': 'Desserts', 'group': 'sweet', 'title': 'Dumb', 'img': 'dumb-cafe', 'live': 'https://dumb-cafe.vercel.app/',
     'desc': 'Desserts and coffee in Surat: your local cookie dealer and home of the viral molten cookie.'},
    {'tag': 'Cafe', 'group': 'cafe', 'title': 'Maybac', 'img': 'maybac-cafe', 'live': 'https://maybac-cafe.vercel.app/', 'case': 'maybac-cafe',
     'desc': 'A luxury cafe and patisserie at International Wealth Centre, Vesu. Home of the Sleeping Teddy.'},
    {'tag': 'Pizzeria', 'group': 'food', 'title': 'Oscar Pizza', 'img': 'oscar-pizza', 'live': 'https://oscar-pizza.vercel.app/',
     'desc': 'Pure-veg pizzeria and the 101-dish Rajbhog unlimited buffet at Aagam Vivianna Mall, Vesu.'},
    {'tag': 'Bakery', 'group': 'sweet', 'title': 'The Cakesmith', 'img': 'the-cakesmith', 'live': 'https://the-cakesmith-surat.vercel.app/', 'case': 'the-cakesmith',
     'desc': 'Designer, fully eggless custom cakes, hand-built in a small studio on VIP Road, Vesu.'},
    {'tag': 'Cafe', 'group': 'cafe', 'title': 'Sukoon', 'img': 'sukoon-cafe', 'live': 'https://sukoon-cafe-eight.vercel.app/',
     'desc': 'An all-day vegetarian cafe, studio and turf in Vesu. A site built to make you slow down.'},
    {'tag': 'Pizzeria', 'group': 'food', 'title': "P'S Delicacies", 'img': 'cafe-restaurant', 'live': 'https://cafe-restaurant-umber.vercel.app/',
     'desc': 'Italian-style veg pizza in Bardoli and Surat: pizzas that talk to your taste buds.'},
    {'tag': 'Restaurant', 'group': 'food', 'title': "Nini's Kitchen", 'img': 'ninis-kitchen', 'live': 'https://ninis-kitchen.vercel.app/',
     'desc': 'Pure-vegetarian North Indian, Italian and Lebanese on the third floor of The One, Vesu.'},
    {'tag': 'Landscape', 'group': 'brand', 'title': 'GreenLands', 'img': 'greenlands', 'live': 'https://greenlands-lac.vercel.app/', 'case': 'greenlands',
     'desc': 'Landscape design, gardening and horticulture services in Mumbai, growing since 1940.'},
    {'tag': 'Restaurant', 'group': 'food', 'title': "K's Antarvan", 'img': 'ks-antarvan', 'live': 'https://ks-antarvan.vercel.app/', 'case': 'ks-antarvan',
     'desc': 'A glasshouse restaurant on Vesu Canal Road: hot stone bowls, dim sum, sushi and tandoor under a glass roof.'},
    {'tag': 'Cafe', 'group': 'cafe', 'title': '3 Story', 'img': '3-story-cafe', 'live': 'https://3-story-cafe.vercel.app/',
     'desc': 'A family-run, open-air cafe resto on Bhimrad Road with stone-oven pizza and hand-brewed coffee.'},
    {'tag': 'Cafe', 'group': 'cafe', 'title': 'Café Beats Arena', 'img': 'cafe-beats-arena', 'live': 'https://cafe-beats-arena.vercel.app/',
     'desc': 'An open-air garden cafe in Piplod with rooftop seating, DJ nights, sizzlers and thick shakes.'},
]

WORK_FILTERS = [('all', 'All'), ('cafe', 'Cafés'), ('food', 'Restaurants'), ('sweet', 'Bakery & desserts'), ('brand', 'Brands')]

# ------------------------------------------------------------------
# TEAM — the people clients work with. Add more people here.
# ------------------------------------------------------------------
TEAM = [
    {'name': 'Rudra', 'role': 'Websites & development', 'initial': 'R',
     'bio': 'Plans, designs and builds Synthworks websites, from the first call to launch day and the support after.'},
]

# ------------------------------------------------------------------
# TESTIMONIALS — genuine client words only, with permission.
# Leave empty to hide the section. Example:
# {'quote': '...', 'name': 'Full name', 'role': 'Owner, Business name', 'case': 'maybac-cafe'},
# ------------------------------------------------------------------
TESTIMONIALS = []

# ------------------------------------------------------------------
# FAQ — real questions customers ask before they enquire
# ------------------------------------------------------------------
FAQ = [
    ('How much does a website cost?', 'It depends on the number of pages, the features you need (bookings, menus, ordering) and how much content we create. After a free consultation you get a fixed, written quote, and if you tell us whether you want a one-time project or a monthly plan, we will suggest what fits.'),
    ('How long does it take?', 'Most small-business websites take 2 to 5 weeks from an approved plan to launch. Branding, SEO and automation projects have their own timelines, shown on each service page and confirmed in your quote.'),
    ('Do you use templates?', 'No. Every website and design is made from scratch for your business. That is why our sites do not look like everyone else’s.'),
    ('Will my website work on phones?', 'Yes. We design mobile-first and test every site on phones, tablets and desktops before launch.'),
    ('Do you help with Google and SEO?', 'Every website we build includes on-page SEO basics: page titles, descriptions, headings, image alt text and a sitemap. Ongoing SEO (audits, optimisation and reporting) is a separate service.'),
    ('What happens after launch?', 'Every website includes a support period for fixes after launch. After that you can choose a monthly maintenance plan for updates, security and content changes.'),
    ('Do you only work with businesses in Surat?', 'Most of our clients are in Surat and Mumbai, but we work remotely with businesses across India. Calls, WhatsApp and video meetings work just as well.'),
    ('What do you need from me to get started?', 'Just a short conversation about your business and goals. If you have a logo, photos or websites you like, bring them, but you do not need anything ready to book the consultation.'),
]

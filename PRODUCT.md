# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Primary: recruiters, hiring managers, and peers evaluating Sumit's professional background. Secondary: anyone who encounters the site through search or social. The site serves as a persistent professional identity — not tied to an active job search.

## Product Purpose

A personal portfolio and writing site that communicates Sumit Kumar Pandit's professional identity: 11+ years as a full-stack engineer across consumer SaaS, healthcare, consulting, and enterprise SAP, now leading technical direction and moving into engineering management. The site pairs the career record with a blog about engineering leadership in the AI age. It should feel credible, unhurried, and human — not like a template.

## Positioning

An engineering leader for the AI age: someone who leads teams that ship with AI without lowering the bar, and who writes about AI-assisted delivery, careful code review, and the move from building to leading. Use engineering-leader language, not a formal Engineering Manager title, until that title is formal. The site should reflect the same sensibility as the work: substance over flash, clarity over cleverness, judgment over hype.

## Operating Context

- Eleventy-built static site hosted on GitHub Pages, deployed by GitHub Actions from `main`.
- Sections: Hero, Experience (4 companies), About, Writing, Skills, Recognition, Contact.
- Blog at `/blog/` with Atom feed at `/blog/feed.xml`, sitemap, and a custom 404.
- Mobile responsive; no theme toggle.
- One published post plus drafts; the older Advaita Vedanta post in `src/posts/` is not part of the professional blog.

## Capabilities and Constraints

- Static output only — no server, no database, no client framework.
- Markdown posts build through Eleventy; no CMS.
- Must work on mobile (currently responsive).
- No analytics or tracking.
- Email is lightly obfuscated in JS.
- CI checks HTML, SEO metadata, links, accessibility, Lighthouse budgets, and Markdown before merge.
- Design should be clean, minimal, and not template-like.

## Brand Commitments

- Name: Sumit Kumar Pandit
- Location: Bengaluru, India
- Accent color: blue (#2F5BEA) on warm neutral paper (#F7F7F4).
- Tagline: "I lead a team that ships with AI — without lowering the bar."
- How I work: ship small, measure, iterate. prefer boring tech that scales. use AI for leverage, not a substitute for judgment. review code like a teacher, not a gatekeeper. mentor > manage.

## Evidence on Hand

- 4 company roles with dates and bullet points (Onclusive, Cerner, EY, IBM).
- 5 recognition awards with org and year.
- Skill groups: Languages, Frontend, Backend & APIs, Data & tools, Leadership.
- One published post ("Why I'm writing about engineering leadership in the AI age") and two drafts.
- One social preview image (assets/og.png), one professional portrait (assets/sumit-profile.jpg), and four company logo SVGs (assets/logos/).
- No project screenshots or testimonials.

## Product Principles

- Substance over decoration: content and clarity first, effects second.
- Should not look like a template — needs a distinct but restrained identity.
- Mobile-first responsive.
- Fast load, no dependencies beyond Google Fonts.
- Accessible: keyboard navigation, focus states, reduced motion support.

## Accessibility & Inclusion

- Existing: prefers-reduced-motion support, focus-visible outlines, semantic HTML, aria labels. Preserve these.

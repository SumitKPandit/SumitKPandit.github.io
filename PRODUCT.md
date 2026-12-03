# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Primary: recruiters, hiring managers, and peers evaluating Sumit's professional background. Secondary: anyone who encounters the site through search or social. The site serves as a persistent professional identity — not tied to an active job search.

## Product Purpose

A personal portfolio that communicates Sumit Kumar Pandit's professional identity: 11+ years as a full-stack engineer across consumer SaaS, healthcare, consulting, and enterprise SAP, with a transition into engineering management. It should feel credible, unhurried, and human — not like a template.

## Positioning

A senior engineer who builds things that hold up under real usage, mentors like a teacher, and prefers boring tech that scales. The site should reflect that sensibility: substance over flash, clarity over cleverness.

## Operating Context

- Single-page portfolio hosted on GitHub Pages (static HTML/CSS/JS, no build step).
- Sections: Hero, Experience (4 companies), About, Skills, Recognition, Contact.
- Mobile responsive; no theme toggle.
- One blog post exists in src/posts/ but is not linked from the site.

## Capabilities and Constraints

- Static site only — no server, no database, no framework. HTML/CSS/JS in one file.
- Must work on mobile (currently responsive).
- No analytics or tracking.
- Email is lightly obfuscated in JS.
- Design should be clean, minimal, and not template-like.

## Brand Commitments

- Name: Sumit Kumar Pandit
- Location: Bengaluru, India
- Accent color: blue (#2F5BEA) on warm neutral paper (#F7F7F4).
- Tagline: "Building things that hold up under real usage."
- How I work: ship small, measure, iterate. prefer boring tech that scales. review code like a teacher, not a gatekeeper. mentor > manage.

## Evidence on Hand

- 4 company roles with dates and bullet points (Onclusive, Cerner, EY, IBM).
- 5 recognition awards with org and year.
- Skill groups: Languages, Frontend, Backend & APIs, Data & tools, Leadership.
- One blog post (Advaita Vedanta) in src/posts/, not linked.
- One professional portrait (assets/sumit-profile.jpg) and four company logo SVGs (assets/logos/).
- No project screenshots or testimonials.

## Product Principles

- Substance over decoration: content and clarity first, effects second.
- Should not look like a template — needs a distinct but restrained identity.
- Mobile-first responsive.
- Fast load, no dependencies beyond Google Fonts.
- Accessible: keyboard navigation, focus states, reduced motion support.

## Accessibility & Inclusion

- Existing: prefers-reduced-motion support, focus-visible outlines, semantic HTML, aria labels. Preserve these.

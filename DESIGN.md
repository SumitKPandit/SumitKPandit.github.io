# Design System

<!-- impeccable:design-schema 1 -->

## Platform
web

## Visual World
Modern Minimal — a quiet, editorial portfolio and writing site. Warm neutral paper, near-black ink, hairline rules, and one blue accent. Inter carries the reading; JetBrains Mono marks metadata, dates, and section labels. The hero is a single composed grid with the portrait as the only large image. Company logos are monochrome SVG marks that reveal brand color on hover. The career record is the centrepiece, not a decorative timeline. The blog keeps the same shell and type system: a single reading column, dates in mono, no cards or decoration.

## Color
- Background: #F7F7F4 (warm neutral paper)
- Surface: #FFFFFF (portrait frame, menu panel)
- Text: #141412 (near-black)
- Text secondary: #3D3D38
- Text muted: #6F6F68
- Line: #DEDED7
- Line strong: #C7C7BF
- Accent: #2F5BEA (blue)
- Accent soft: #EDF1FF
- Accent light: #A8BAFF (on the dark contact panel)
- Selection: rgba(47, 91, 234, 0.18)
- Contact panel: #141412 with #FFFFFF text

## Typography
- Display/body: Inter (400, 500, 600)
- Mono: JetBrains Mono (400, 500)
- Hero name: clamp(44px, 6.2vw, 80px), line-height 0.95, tracking -0.055em. One line on desktop; “Sumit” / “Kumar Pandit” below 860px.
- Section headings: clamp(30px, 3.2vw, 44px), line-height 1.05, tracking -0.045em.
- Body: 16px / 1.55; secondary text 14–15px; lead clamp(20px, 1.6vw, 23px) / 1.38.
- Labels: 11px JetBrains Mono, uppercase, tracking 0.08em.
- Role titles: 21px / 1.25, weight 600, tracking -0.025em.
- Post title: clamp(38px, 4.8vw, 60px), line-height 1.02, tracking -0.05em.
- Post body: 18px / 1.75, secondary ink; 17px below 860px.

## Spacing
- Wrap: min(1200px, 100% - 96px); gutters 48px desktop, 32px at 1024px, 24px at 860px, 20px at 560px.
- Hero: 72px top / 80px bottom desktop; 48px / 64px mobile.
- Sections: 96px vertical desktop; 64px mobile.
- Experience rows: 40px vertical, 48px column gap; 32px vertical on mobile.
- Section head: 48px bottom margin; 32px on mobile.
- Content measure: 38ch lead, 34ch section note, 64ch body.
- Blog index: 820px reading column, 88px top / 96px bottom desktop; 56px / 72px mobile.
- Blog post: 840px header, 720px body and footer, 80px top / 96px bottom desktop; 48px / 72px mobile.

## Layout
- Hero: one grid, 1fr / 0.6fr, 80px column gap. Name and meta stack above the intro in the left column; the framed portrait spans both rows on the right. Below 860px it becomes a single column: name/meta, portrait, intro.
- Experience: 160px aside (logo + tenure) and 1fr main (company label, role, outcome, bullets); 140px aside at 1024px; one column at 860px.
- About: 1fr / 1.2fr, 80px gap; one column at 860px.
- Skills: 200px label / 1fr value rows; stacked at 860px.
- Recognition: 1.4fr / 1fr / 80px rows; 1fr auto at 860px.
- Contact: 1.1fr / 1fr on ink; one column at 860px.
- Footer: 1.4fr / 1fr / 1fr; two columns at 860px, one at 560px.
- Nav: 72px desktop, 64px mobile; links collapse into a details menu at 860px.
- Blog index: one centred 820px column; head, hairline-bounded post rows, and RSS link share the same left edge.
- Post: 840px header and 720px body, both centred; body text stays narrower than the title for hierarchy.

## Components
- Buttons: solid ink, 1px ink border, 48px min height, no radius, white text.
- Links: 1px bottom rule with 2px offset; accent on hover.
- Portrait: white surface, 1px border, 10px padding, square image.
- Logos: SVG, 140×32 desktop, 120×28 at 860px, 110×26 at 560px. Monochrome at rest (brightness(0) + 70% opacity); brand colors on hover; brand colors on touch.
- Menu: details/summary; panel with separators between links only, no divider before the first link.
- Experience outcome: blue left rule and a short outcome line above the original bullets.
- Awards: name / organization / year rows with hairline rules.
- Blog rows: mono date in a 150px column, title and description in the main column; hairline separators; title turns accent on hover.
- Blog post: mono byline (date · reading time), readable 720px measure, blue left rule on blockquotes.

## Motion
- Hover and focus transitions: 0.15–0.2s cubic-bezier(0.16, 1, 0.3, 1).
- No scroll reveal or entrance animation.
- Smooth scrolling, disabled under prefers-reduced-motion.

## Accessibility
- Focus-visible: 2px solid accent, 3px offset; white outline on the contact panel.
- Reduced motion: smooth scroll off, transitions/animations reduced to 0.01ms.
- Semantic landmarks, skip link, ARIA labels, and a real details/summary menu.
- Text contrast meets WCAG AA; the dark contact panel uses white text.

# Design System

<!-- impeccable:design-schema 1 -->

## Platform
web

## Visual World
Engineering Blueprint — systematic, annotated, precise. The grid is the design. Deep navy on light blue-gray. Monospace for metadata, clean sans-serif for content. Every element earns its place.

## Color
- Background: #F0F4F8 (light blue-gray, blueprint paper)
- Surface: #FFFFFF (white panels)
- Text: #1B2A4A (deep navy)
- Text dim: #3A4F6F
- Text muted: #5A6B8A
- Line: #C8D2DE
- Line light: #DCE3EB
- Selection: #1B2A4A on #F0F4F8

## Typography
- Display/body: Manrope (300-800)
- Mono: JetBrains Mono (400, 500)
- Scale: 11px (labels), 12px (tags, meta), 13px (nav, role titles), 14px (body small), 15px (experience bullets), 16px (body), 17px (hero role), clamp(1.4-1.8rem) (section headings), clamp(3-5rem) (hero name)
- Tracking: -0.03em on display, -0.02em on headings, -0.01em on nav name, 0.1-0.12em on uppercase labels

## Spacing
- Section padding: 72px vertical
- Grid gap: 40px (section row), 28-40px (skills grid)
- Card/role padding: 28px vertical
- Max content width: 1080px
- Content max-width: 68-72ch

## Layout
- Single column within max-width container
- Section rows: 160px label column + 1fr content
- Skills: auto-fill grid, minmax(180px, 1fr)
- Experience: stacked roles with top borders
- Recognition: flex rows with space-between

## Components
- Tags: 12px, 3px 8px padding, 1px border, white background
- How I work box: white surface, 1px border, mono label
- Role cards: top border, no nesting
- Contact links: bottom border, hover darkens

## Motion
- Scroll reveal: opacity + translateY(8px), 0.5s ease, threshold 0.12
- Respects prefers-reduced-motion

## Accessibility
- Focus-visible: 2px solid outline, 3px offset
- Reduced motion support
- Semantic HTML with ARIA labels
- Color contrast: WCAG AA compliant

---
name: ui-spacing
description: >-
  Use when building, editing, or reviewing a website or UI, and whenever someone
  reports cramped or uneven spacing, wrapped pills/chips/tabs/buttons, section
  padding problems, or sticky-header overlap. Run it before calling a layout
  done.
---
# UI spacing

Use this whenever a page or component is being built, changed, or visually reviewed — especially pill, chip, tab, or button groups, and whenever spacing is called out. This is a pass of its own, not something to notice later if it looks off.

## Principles

- Spacing is a system, not leftover pixels. Related items share one gap; the space around a group is separate from the space between items in it.
- A wrapping group is no longer one capsule. Once items wrap to a second row, drop the single-pill track (tight padding, `border-radius: 999px` on the container, no gap) and treat each item as its own pill with even row and column gaps.
- Use `gap` on the flex or grid container. Do not fake spacing with only container padding, or with margins on some children and not others.
- Interactive targets need a 44×44 px minimum and a clear gap (at least 8px, typically 10–16px) so a thumb can hit one control without hitting the next.
- Vertical rhythm stays consistent: heading, then supporting line, then controls, then the content they reveal. None of those should collide or sit tighter than the gap used inside the control group.
- Mobile is its own layout. Check wrap points by narrowing the viewport, not by assuming 390px and desktop are enough. Mid widths (around tablet) are where wrap often breaks first.

## Checklist (all must be yes)

1. Clustered pills, chips, tabs, tags, or buttons use `gap` (row and column), including after they wrap.
2. A group that wraps is not still styled as one capsule.
3. Adjacent tap targets are not touching and are at least 44×44 px.
4. Heading → subcopy → controls → content below have even, readable vertical space.
5. Sticky or fixed headers do not overlap the first heading, buttons, or other controls at the top of a section.
6. Nothing overflows horizontally at the narrowest target; flex/grid children can shrink or wrap (`min-width: 0` or `flex-wrap` as needed, `max-width: 100%` on media).
7. Section padding uses a smaller scale on a narrow screen than on desktop; there are no huge empty bands and no cramped stacks.
8. Verified at ~390px, a mid width where the group wraps, and desktop, in one pass. The same spacing issue is not left to come back on the next page that reuses the component.

## How to fix a wrapped pill or tab cluster

```css
.cluster {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  align-items: center;
  gap: 12px;
  background: transparent;
  border: 0;
  padding: 0;
  max-width: 100%;
}
.cluster > * {
  margin: 0;
}
```

Keep the pill shape on the items, not on the wrapping container. Selected and unselected states must still be visually distinct after any color override.

## Do not

- Ship a layout after checking only desktop, or only one phone width.
- Patch a single reported gap and skip other clusters on the same page that use the same pattern.
- Use negative margins or `overflow: hidden` to hide a spacing collision.

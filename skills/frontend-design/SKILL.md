---
name: frontend-design
description: >
  Design, build, restyle or critique frontend interfaces for apps, dashboards,
  landing pages and components, including focused UI fixes. Use the relevant
  design references for responsive layout, typography, colour palettes and
  themes, navigation, interaction or motion. Use the design brief for a new
  flow or redesign. Inspect the running UI with eyes-on in both themes.
---

# Frontend Design

Follow the brief and the project's `DESIGN.md`. Make each visual choice serve
the person using the page and the page's main job.

## Before You Build

- Name the user, the outcome they need, and the page's single job. Design the
  smallest complete workflow first, including its empty, loading, error and
  success states, before you choose a shell or navigation.
- When improving existing UI, look at it running first (`eyes-on`). Keep the
  conventions that work and change the few things with the most impact.
- Ask only when an unknown would change the workflow, content priority, or
  visual direction. Otherwise state the assumption and proceed.
- Write a short plan before a new screen or redesign. Name the direction,
  structural system, type and colour roles, and one distinctive element.
- Choose the direction from the subject and the brief, not from habit. When
  the brief pins a direction, execute it fully and precisely. When an axis is
  free, ask whether your choice would appear unchanged for an unrelated
  product. If so, find a reason in this subject or change it.

## Design decisions

Read `DESIGN.md` before material decisions. For substantial design work,
create or update it using the [design brief](references/design-brief.md).
Record decisions, reasons and the project's palette, typefaces and signature
elements. Keep critiques read-only.

- [Layout](references/layout.md) covers structure, repeated items, forms,
  reading pages, dense data and narrow screens. Keep the primary action
  visible, reserve space for loading states and avoid horizontal page scroll.
- [Typography](references/typography.md) covers type roles, labels and
  headings. Use each role consistently across widths.
- [Colour and themes](references/colour.md) covers palette comparisons,
  identity and status. Support light and dark with `prefers-color-scheme`.
  Give status a second cue beyond colour.
- [Wayfinding](references/wayfinding.md) covers navigation, progress,
  anchored sections and keyboard focus after a jump.
- [Interaction and motion](references/interaction.md) covers control states,
  feedback and transitions. Keep the current state readable throughout.

## Copy

Words are design material. Name things by what people control and recognise,
not by how the system is built. Keep action names consistent through a flow.
Empty and error states say what happened and what to do next. Use labels
to name fields and examples to show valid input.

## Accessibility Bar

Meet this on every surface you build or change. `DESIGN.md` can only raise it.

- Text someone must read is at least 4.5:1, including small labels, numerals
  and secondary text. Only text of 24px or more, or about 19px or more at
  weight 700+, counts as large and may drop to 3:1. A 19px semibold label is
  normal text. Judge size from the computed style at each width. Narrow layouts
  often shrink text below the large threshold. Coloured text on light
  backgrounds fails most often: compute its ratio in both themes at the narrow
  width. Meaningful non-text marks are at least 3:1.
- Every link and button keeps an accessible name at every width. When
  responsive CSS hides a control's text (a wordmark, a button label), give it
  an `aria-label`. Placeholder text is not a name.
- Focus is visible, follows the layout order, and is never hidden under
  sticky chrome. A keyboard user can reach every action and skip repeated
  chrome. Dialogs hold and return focus.
- Every interactive element is at least 24px, and about 44px on touch
  screens: buttons, toggles, navigation, chips, and stacked link lists such as
  footers.
- Toggles and segmented controls expose their state (`aria-pressed` or
  `aria-checked`), not only a visual change.
- Reduced motion is honoured.
- Before handoff, run an automated scan (axe or similar) at a narrow and a wide
  width in both themes. Check needs-review items and coloured text manually.
  Fix contrast and naming failures or report them in a critique.

## Implement In Context

Follow the project's framework, components, CSS approach and tokens when they
are coherent. Use semantic HTML and tokens for repeated values. Do not add
fonts or assets whose licence or loading is unknown, and do not load families
the page never uses. Build the working interface with realistic content.

## Verify the interface

Inspect the first working piece at desktop and narrow widths in both themes.
Exercise the navigation, scroll past the first view, compare repeated items
and inspect the reachable states. Recheck the result after each visual fix.

- Can a newcomer identify the page's purpose, current state and main action?
- Do repeated items share structure, field order and shape? Are identity
  colours distinct from one another and from status colours?
- Can people tell where they are, move in both directions and reach the
  right content with the keyboard?
- Did both the scan and manual checks cover both themes and widths? Do
  controls keep their names when visible labels disappear?

For implementation, fix the largest problem first, then polish and remove
unused type, tokens and decoration. Report what changed, the workflow or
state prioritised and what you verified.

For critique, rank findings as blocking, should-fix or polish. Name the
affected user, observation and smallest fix. A blocker prevents someone
from completing the task, telling the state or operating a control.

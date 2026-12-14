---
name: eyes-on
description: >
  Visually verify, review or debug a rendered change on a page, component,
  dashboard, email, terminal or native interface. Inspect screenshots of the
  running surface. Use browser capture for URLs, the terminal lifecycle for
  terminal or native drives and the eyes note template for detailed reports.
  Skip changes with no visible or operable surface.
---

# Eyes on

## Exercise the real surface

1. Name the user action and the visible outcome. Run the project's own
   app using its local instructions. If the app or browser cannot start,
   report the blocker. Source and DOM checks cannot prove appearance.
2. Click, type or submit as the user would. Loading the URL suffices only
   for a resting page. Record what you did.
3. Save and open every image. Compare before and after in the same session
   for loading, toggles, label changes and other responses to input.
   - [Browser capture](references/browser-capture.md) uses
     [see.mjs](scripts/see.mjs) for desktop and phone in light and dark.
     Capture interactive states in the session that produced them.
   - For terminal or native windows, save a PNG with the computer-use tool.
     Follow the [terminal lifecycle](../create-verification-skill/references/terminal-lifecycle.md).
     Prove normal exit separately and close only windows or tabs this run owns.

## What you are judging

Answer these from the pictures, in concrete visual terms. "It looks fine" and
"the node is present" both fail the note.

- **Behavior.** The action changed the picture in the way the feature claims.
  Compare the before and after when the change is a response to input.
- **Stillness.** Across those two pictures, the control and its neighbors keep
  their box. A loading state, a new label, or a control that appears does not
  shift the row, change a sibling's width, or push a neighbor off the screen.
  A control that is not ready yet is disabled in its final slot.
- **Siblings.** Actions in one group share size, placement, and motion. One
  button animating while its pair does not, or one dropping onto its own
  line, fails.
- **Attachment.** The control and the thing it changes share a boundary.
  Detail for a selection appears on that selection. Tabs read as the switch
  for the panel under them. An empty status region is absent, not a blank strip.
- **Fit.** Type, radius, border, elevation, and color roles match the
  neighbors and the project's design record. A one-off treatment looks pasted
  on, even when the new element is the one you added.
- **Alignment.** Edges and baselines follow the surrounding rhythm. Text is
  not clipped, overlapping, or colliding with a control. Spacing is the
  page's rhythm, not a new gap invented for this block.
- **Hierarchy.** The picture shows the primary action and the current state
  without the source.
- **Width.** The phone picture still lets the person complete the action.
  The desktop picture is not the phone layout stretched.
- **Scheme.** When the surface follows the system theme, light and dark both
  keep text readable and surfaces distinct.

The project's design record wins on palette and character. This skill does
not invent a new visual direction.

## Report the result

Write a short [eyes note](references/eyes-note.md) with the action, image
paths, concrete observations by width and theme, and a verdict. Include any
unresolved issue. For implementation, fix misses in scope, then capture and
inspect fresh evidence. In a review, report findings without editing.

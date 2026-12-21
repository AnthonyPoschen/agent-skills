# Colour and themes

When someone is choosing a palette, let them compare a few named candidates on
a real screen of the product (a local-only switcher), then keep only the
winner's tokens.

## Roles and contrast

- Keep most of the surface neutral and give colour a job: action, state, or
  identity. One family per job.
- State colours mean state and stay the same on every item. Identity colours
  identify. Never let an identity colour read as a warning or error, and never
  colour state by identity.
- When sibling items each get an identity colour, choose the set together and
  check it side by side in both themes. Every pair should read as clearly
  different at a glance (aim for roughly ΔE 25), apart from the state colours,
  and saturated enough to read as a colour, not as ink. Neighbours in a
  spectrum (blue, indigo, violet) read as one family. When hue separation runs
  out, separate by lightness, shape, label or placement rather than forcing
  more hues. An item's identity (colour, type voice) carries everywhere the
  item appears: overview strips, navigation and its own card. Where it colours
  text, darken the light-theme variant until that text passes.
- Colour is never the only signal for status, selection or errors. When
  colour, shape or size encodes something that isn't self-evident, say what it
  means on the page with a short key or legend.
- Build both a light and a dark theme and follow `prefers-color-scheme`. If
  there is a theme toggle, remember the choice and switch without a flash.
- Design the dark theme rather than inverting it: lift accents so they hold
  contrast on dark, flip the primary emphasis, keep hairlines dim but
  visible, raise surfaces instead of relying on shadows, then recheck every
  label against the [accessibility bar](../SKILL.md#accessibility-bar).

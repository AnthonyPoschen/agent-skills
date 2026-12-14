# Interaction and motion

- Cover the states that can occur: hover, focus, active, selected, disabled,
  loading, empty, error, success. Hover, focus and selected look distinct.
  Information the user needs is in the resting state, not only on hover.
- Expose the decision the person is making, not every capability the system
  has. Put advanced options behind interaction, and keep committed choices
  visible and reversible.
- Make primary and destructive actions easy to tell apart before they are
  taken. If an action is unavailable, say why beside it.
- Motion shows cause, effect, continuity or reading order. Keep it short and
  interruptible, animate `transform` and `opacity`, and put hover effects
  under `@media (hover: hover)`. Skip motion people will see many times a
  day.
- Motion never makes the current state unreadable, not even mid-transition.
- Prefer native scrolling. Under `prefers-reduced-motion: reduce`, drop
  movement and keep the state changes.

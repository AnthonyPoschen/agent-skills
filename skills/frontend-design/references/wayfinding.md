# Wayfinding

- On a long page or flow, help people answer: how far am I, where am I, and
  what comes next. One element can carry progress, contents and navigation
  together.
- Navigation aids carry real information and are operable. Section names in
  them are real links whose labels match the headings, the current one is
  marked (`aria-current`), and they sit early in the tab order. Any control
  that moves the reader (a progress scale, a minimap) also has a keyboard
  path. Do not draw an indicator that looks interactive and is not.
- When you build a section rail or contents list, make sure it includes:
  previous and next placed around the list, as links like the section items;
  the state of each section shown with words ("here", "next", "read") or
  proportion, not only a paler tone; every label at 4.5:1 or better; and after
  a jump, focus moved into the target section so keyboard and screen-reader
  users land where they asked to go.
- Keep numbering and names consistent between headings, navigation and
  progress.
- On narrow screens, collapse wayfinding into a compact, stable bar that keeps
  the current position, previous and next links, and a menu of every section.
  Keep progress clearly visible (a bar people can see, not a faint hairline)
  and the bar short enough not to crowd the content.

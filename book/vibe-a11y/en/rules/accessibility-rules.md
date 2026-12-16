# Accessibility starter rule set

The "copy-and-paste rules" from Chapter 8 of *Accessible Vibe Coding*.
Paste them into your project's AI rules file (CLAUDE.md, AGENTS.md, Cursor rules, and so on).

```markdown
## Accessibility rules (apply to all UI work)

Every feature in this project must work for keyboard-only users and screen
reader users. Follow the rules below without exception.

### Structure
- Clickable elements: use <button> for actions and <a href> for navigation.
  Never use div or span with onclick. Never imitate a button with role and
  tabindex.
- Use headings <h1> to <h6> in order. Never skip a heading level for styling.
- Build the page structure with <header>, <nav>, <main>, and <footer>
  landmarks.

### Images and color
- Give every <img> an alt attribute. If an image carries information,
  describe it. If it's decorative, use alt="" (empty). Never put a file name
  in alt.
- Keep the contrast ratio between text and its background at 4.5:1 or higher
  (3:1 for large text).
- Never show a state with color alone. Pair color with an icon or text.

### Forms and interaction
- Connect a <label> to every input field. Never use a placeholder in place
  of a label.
- Show error messages as text and connect each one to its field.
- When a modal opens, move focus into it. When it closes, return focus to
  the element that opened it. Esc must close it.
- Never remove the focus indicator (outline). Restyling it is fine;
  removing it is not.

### Mobile, motion, and document
- Never block zoom in the viewport (no user-scalable=no, no maximum-scale).
- Never use a positive tabindex. Size text in rem, with body text at
  1rem (16px) or larger.
- Include prefers-reduced-motion handling in every animation.
- Set lang on <html> to the page's language (e.g., lang="en") and give every
  page a <title> that describes it.
- Never signal a screen update only visually. Announce status messages
  with role="status" as well.

### How to work
- After writing UI code, check it against these rules yourself. This includes
  edits to existing code. Fix any issue you find, and show what you checked
  in your response.
```

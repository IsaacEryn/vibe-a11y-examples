# Accessibility rule sets

The two "copy-and-paste rules" blocks from Chapter 8 of *Accessible Vibe Coding*.
Paste them into your project's AI rules file (CLAUDE.md, AGENTS.md, Cursor Rules, and so on).
The basic rules (Rules 8-1) are enough to start. If your project has a color palette, video, or anything that moves on its own,
or if it's already live, pick the groups that apply from the optional additions (Rules 8-2)
and paste them under the basic rules.

## Rules 8-1. Accessibility starter rule set

```markdown
## Accessibility rules (apply to all UI work)

Every feature in this project must work for everyone. Don't shut out people who use only a keyboard, listen with a screen reader, zoom in, or have trouble telling colors apart.

- Target conformance level: WCAG 2.2 Level AA. Do not aim for AAA, but where a rule below is stricter than AA, follow the rule below. Before going ahead with any decision that could fall short of Level AA, flag it.
- When you report an accessibility finding, cite the WCAG 2.2 success criterion number.

### Structure and names
- Use <button> for actions and <a href> for navigation. Never use div or span with onclick. Never imitate a button with role and tabindex.
- Don't add ARIA where an HTML element already does the job. When you use an ARIA state, keep it in sync with what's on screen.
- Use headings <h1> to <h6> in order (change text size in CSS, not by skipping a level), and build the page structure with <header>, <nav>, <main>, and <footer> landmarks.
- Set lang on every document to the page's language (e.g., lang="en"), and give each page its own title in the format "Page name – Site name".
- Give every <img> an alt attribute. If an image carries information, describe it. If it's decorative, use alt="". Never put a file name in alt.
- Give icon-only buttons and links a name that says what they do (aria-label).

### Color and text
- Keep the contrast ratio between text and its background at 4.5:1 or higher (3:1 for large text).
- Never show a state with color alone. Pair color with an icon or text.
- Size text in rem, with body text at 1rem (16px) or larger.

### Forms and interaction
- Connect a <label> to every input field. Never use a placeholder in place of a label.
- Write each error message to say what went wrong, why, and what to do about it. Place it as text directly below the field and connect it to the field.
- Build modals with the dialog element and showModal(). Focus moves into the modal when it opens, returns to where it was when it closes, and Esc closes it.
- Never remove the focus indicator (outline). Restyle it with :focus-visible.
- Never use a positive tabindex. To change the order, change the order in the code.
- Never signal a screen update only visually. Put status messages in a role="status" area that is already on the page.

### Mobile and motion
- Never block zoom in the viewport (no user-scalable=no, no maximum-scale).
- Make every touch target (except links inside a sentence) at least 44×44px, with at least 8px between adjacent targets.
- Never build interactions that work only by gesture. Always provide a tap alternative.
- Include prefers-reduced-motion handling in every animation.

### How to work
- Don't fix accessibility by adding a widget or overlay. Fix the code.
- After writing or editing UI code, check it against these rules yourself. Fix any issue you find, and show what you checked in your response. If a rule is hard to follow, explain why instead of working around it.
```

## Rules 8-2. Optional accessibility additions

```markdown
## Accessibility rules: optional additions
(Paste only the groups that apply, below the basic rules.)

### If you have a color palette, a dark mode, or images with text
- Use colors only from the palette below. [body, background, accent, error, and success color values]
- When you add or change a color, check the contrast in both light and dark modes and report the result.
- Don't put text in images. If unavoidable, use the same text as the alt.

### If you use sound or video, or anything moves on its own
- Don't play audio automatically. Play it when the user presses play.
- Include a caption track with every video.
- Put a text transcript on the same page as any audio content.
- When adding media, if the caption or transcript file is missing, don't write the code yet. First list the files you need and ask me for them.
- Add a pause button to anything that moves on its own, such as banners, carousels, and video. Never build elements that flash more than three times per second.

### If your app changes views (SPA) or reacts to shaking or tilting
- Every time the view changes, give the new view's h1 tabindex="-1", move focus to it, and update the document title.
- Let people turn off actions triggered by shaking or tilting.

### If you're fixing or running something already built
- When you edit an existing file, also fix any accessibility issues you find in that file, and report what you fixed.
- When you add a banner, a notice, or an image, check the alt text, focus order, and color contrast too, and if there's a problem, tell me before you write the code.
- When asked to run an accessibility check, use the list in a11y-targets.md as the target.
- When you judge a screen, don't stop at whether it meets the success criteria. Also check whether a user can finish the task from start to finish, and report it.
```

Chapter 8 of the book explains how to use them and which chapters cover each group of the basic rules.

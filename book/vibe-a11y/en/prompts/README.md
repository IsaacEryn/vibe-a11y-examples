# Copy-and-paste prompts

These are the prompts from the book *Accessible Vibe Coding*, in chapter order.
Copy them as they are, and change the parts in `[square brackets]` to fit your project.

## Chapter 1 — Review with the four testers

```text
Review this screen from the point of view of four people:
1. Someone who uses only a keyboard
2. Someone who listens with a screen reader
3. Someone who views the page zoomed to 200%
4. Someone who can't tell colors apart
For each one, tell me where they get stuck and, if they do, what causes it.
```

## Chapter 1 — Five fixes that improve accessibility and usability together

```text
Review my site against WCAG 2.2 Level AA. Pick the five fixes, in priority order, that would improve both accessibility and usability. For each one, give the estimated effort and what gets better.
```

## Chapter 2 — Review against the four principles

```text
Review this screen against the four WCAG principles: perceivable, operable, understandable, and robust. For each one, answer "met", "not met", or "needs human review". Quote the code behind each answer, and for anything "not met", explain what to fix.
```

## Chapter 4 — Write one page of requirements

```text
Role: a partner who helps me work out the plan for a website or web app.

What I want to build: [describe the idea in one or two sentences]

Write a requirements document with these six sections.
1. One-sentence definition: what I'm building
2. Main users and context: who opens it, in what situation, on what device
3. Core tasks (1-2): what users must be able to complete
4. Screen list: only the minimum the core tasks need
5. What we won't build this time: features to postpone
6. Definition of done: what has to work for a first version to count as finished, written as statements I can verify

Rules
- Don't fill in answers I haven't given by guessing. Mark them [TBD] and leave a question about what I need to decide.
- Don't grow the screen list; propose shrinking it. If a screen could be cut, tell me which one and why.
- Include keyboard-only users and screen reader users in the user definition. Show how that assumption is reflected in each section.

Output: a document with the six sections as subheadings. At the end, add a list of "Decisions still open".
```

## Chapter 4 — Have the AI deploy it

```text
Role: a guide who walks a first-time deployer through the process.
I've almost never used a command line.

Goal: put this project on the internet so I can show people a link.

Go in this order.
1. Decide whether this project is a static site or needs a server, and tell me which files or code you based that on.
2. Compare 2-3 hosting services I can start on for free. Compare: free tier limits, whether commercial use is allowed, whether I can connect my own domain, and how well it fits this project. Put it in a table and recommend one.
3. Write a checklist to run before deployment. Include these four items, without fail.
   - Can I reach the main features using only the Tab key?
   - Does every image have alt text?
   - Does all content stay visible when I zoom the text to 200%?
   - Can every piece of information be understood without relying on color alone?
4. Walk me through deployment on the one you recommended, step by step. For each step, first write one line on what the step does, then give the command to run or where to click.
5. Write a separate checklist to run after deployment. Include: the site loads, the links work, the mobile layout holds up, and the browser shows the connection as secure (HTTPS, checked by clicking the icon in the address bar).

Working rules
- Give me one step at a time, and continue when I say "next".
- Warn me before anything hard to undo (buying a domain, switching to a paid plan, changing a repository's visibility).
- When I paste an error message, explain the cause in one line and give the steps to fix it. If it's a guess, say it's a guess.
```

## Chapter 5 — Project kickoff prompt

```text
From now on, apply the standards below as the default for all UI work in this project. They apply to every request I make after this one.

Goals
- Make every feature of this web app usable by everyone, including keyboard-only users and screen reader users.
- Target standard: WCAG 2.2 Level AA.
- Also required by my client: [standard name, or delete this line]

Always follow these rules
- Use semantic HTML first: <button> for actions, <a href> for navigation.
- Give every image alt text. For decorative images, set alt="" explicitly.
- Connect a <label> to every input field. Never use placeholder text instead.
- Keep the contrast ratio between text and its background at 4.5:1 or higher.
- Never convey information by color alone. Pair color with an icon or text.
- Keep the focus indicator visible. Restyling it is fine; removing it is not.

How to work
- Every time you create or edit UI code, list below the code how you followed these rules.
- If one of my requests conflicts with these standards, don't implement it as asked. Tell me where the conflict is and suggest an alternative first.
- If a rule is hard to follow, explain why instead of quietly working around it.

If you understand these standards, summarize the key points to confirm, and keep applying them to all later work.
```

## Chapter 5 — Screen-by-screen request

```text
Build [what to build, e.g., a booking form].

Purpose of this screen
- The task a user needs to complete here: [core task]
- Information that must appear: [key information]

User conditions
- A keyboard-only user must be able to complete [key journey] from start to finish.
- A screen reader user must be able to understand [key information] in order.
- [1-2 conditions that matter most for this screen]

Rules while building
- Set up the heading structure (h1-h3) first, then place the content inside it.
- Use <button> or <a> for clickable elements. Don't attach click handlers to a <div>.
- If you need a decision I haven't made (wording, colors, detailed layout), ask me instead of deciding on your own.

Report when done
1. A list of the accessibility measures you applied
2. The focus order when I press Tab
3. An indented outline of the heading structure, starting from h1
4. A self-check against the user conditions above. If you aren't sure about an item, mark it "Needs human review."
```

## Chapter 7 — A page request that specifies the structure

```text
Build an About page for a neighborhood cafe.

Structure
- Heading hierarchy: h1 for the cafe name; h2 for Today's Menu, Directions, and Contact.
- Landmarks: header (logo), nav (3 menu links), main (page content), footer (contact details).
- Make the menu items a list, not a table. Build the price comparison as a real table with th elements, scope attributes, and a caption.
- "Send message" is an action, so use a button. Going to the map page is navigation, so use an a element with href.
- Put the contact form in the page as an inline form, not in a modal.

Document
- Set lang="en" and give the page a title in the format "About – Corner Cafe".

When you finish, show the heading structure as an indented outline and list the Tab order.
```

## Chapter 8 — Accessibility starter rule set

```text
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

## Chapter 8 — Optional accessibility additions

```text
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

## Chapter 9 — List fake button candidates

```text
List every element that has a click handler but isn't a <button> or an <a>. Give only the file paths and line numbers. Don't change anything yet.
```

## Chapter 9 — Fix fake buttons in one pass

```text
Role: you're refactoring this project to semantic HTML.
Keep the behavior and the design exactly as they are. The only goal is to replace elements with the correct ones.

Step 1: Investigate
Find every div and span that has a click event and put them in a table.
| File:line | Current element | What it does | Replacement | Reason |
- Classify anything that performs an action as button type="button" and anything that navigates to another page as a href.
- Mark unclear cases "needs review" and give the reason.

Step 2: Fix (only after I approve)
- Fix the approved list one file at a time, and show the changes for each file.
- For a card or any other UI where a large area is clickable, make the heading inside it a link and extend only the click area to the whole card with CSS.
- Don't imitate a button with role="button", tabindex, or onkeydown.
- Keep the existing classes and styles. If needed, reset only the browser's default button styles (border, background, font).
- Tell me in advance about any place where changing the element could change the behavior.

Constraints
- Don't touch divs that aren't clickable.
- Don't change everything at once. Work one file at a time.
```

## Chapter 9 — Verify the fixes

```text
Verify the files you just changed.

List every clickable element in this table:
| File:line | Element used | Reachable by Tab | Enter works | Space works | Role announced by a screen reader | Accessible name |

Rules for your judgment
- Base your judgment on the code. Mark anything you can only know by running it as "inferred from the code."
- For any element that fails even one check, give the cause and a fix.
- Flag names that are empty or meaningless, such as "button" or "click."

Finally, check for problems this change may have introduced: duplicate focus targets, nested interactive elements such as a button inside a link, and any place where existing event delegation broke.
```

## Chapter 10 — Audit every link and button name

```text
Pull the accessible name of every link and button in the project into a table.
Flag groups of duplicate names and generic values like "here", "more", "read more", and "click", and suggest a fix for each. When you keep the visible text unchanged and only add to the name, the visible text must be included in the new accessible name.
```

## Chapter 10 — Audit all image alt text

```text
Audit all alt text in this project.
Scope: every img, inline svg, icon font, and any element that conveys information through a background image.

Step 1: Classification table
| File:line | Image | Category | Current alt | Suggested alt | Reasoning |

Classification criteria
- Informative: if it disappears, information disappears. Put the information that would be lost into the alt.
- Functional: it's inside a link or button. Write what happens when it's pressed, not what it looks like.
- Decorative: nothing is lost if it disappears. Set alt="" explicitly. Never omit the attribute.

Values to ban
- File names, and meaningless values like "image", "photo", and "icon"
- Values that repeat the visible text right next to the image word for word

Additional rules
- If an image contains text, include that text in the alt, and mark in a separate column whether it could be replaced with real text.
- Set aria-hidden="true" on decorative svgs, and give functional svgs an accessible name.
- If you don't know the page context, don't make something up. Mark it "needs human review."

Step 2: Apply
Show me the table first, and apply only the items I approve.
After applying, list the "needs human review" items separately.
```

## Chapter 11 — Fix color contrast across the project

```text
Check and fix the color contrast in this project.

Step 1: Diagnose
Extract every text and background color combination from the CSS and put them in a table.
| Where used | Foreground | Background | Contrast ratio | Threshold applied | At or above threshold |
Thresholds: 4.5:1 for body text; 3:1 for large text (18pt and up, or 14pt and up if bold), and 3:1 for borders, icons, and graphics needed to recognize a control or its state.

Step 2: Propose fixes
For each combination below its threshold, propose an alternative using these rules.
- Keep the hue and adjust only the lightness, so the brand color family stays. Include the contrast ratio after the adjustment.
- For text over a gradient or an image background, judge by the worst spot, and if needed suggest a translucent backing layer behind the text.
- If there are color variables or design tokens, give priority to fixes made at the variable level, not in individual declarations.

Step 3: Check for reliance on color alone
Find UI that tells states apart by color alone: status dots, chart legends, error indicators, required-field markers, and so on.
For each one, suggest whether to add an icon, text, or a pattern.

Before applying anything, tell me which screens this change affects.
If there's a dark mode, check both modes.
```

## Chapter 12 — Check and fix keyboard accessibility across the project

```text
Check this project's keyboard accessibility and fix what you find.

What to check
1. CSS that removes the focus indicator (outline: none, outline: 0, outline: transparent, outline-width: 0, or a box-shadow used to erase the focus ring)
2. Positive tabindex values
3. Places where CSS (order, row-reverse, position) makes the visual order differ from the DOM order
4. Controls that can't be reached from the keyboard. In radio groups, tabs, and menus, Tab goes into the group once and the arrow keys move inside it. That's normal, so don't report it.
5. Widgets that focus can enter but not leave

Report what you find in a table first.
| Item | File:line | Current state | Problem | Proposed fix |

Rules for fixing (after I approve)
- Don't remove the focus indicator. Replace it with one based on :focus-visible. Use at least 3:1 contrast against the background, a thickness of at least 2px, and a small gap with outline-offset.
- Fix positive tabindex values by adjusting the DOM order. If that needs a structural change, tell me first.
- While a modal is open, Tab must not reach the page behind it. Check that Esc gets you out. If there's a way out, it isn't a trap.

After fixing, list the changes file by file, and for each screen tell me whether the Tab order matches the visual order.
```

## Chapter 13 — Audit and fix form accessibility

```text
Audit every form in this project and fix what you find.

Step 1: Field-by-field audit table
| Form | Field | Label linked (for/id) | Name comes from (label / placeholder only) | Required indicator | Autocomplete | Error message placement and link |

Step 2: Fix rules
- For any field that has only a placeholder, add a visible label and keep the placeholder as a format example only.
- Show error messages as text next to the field and link them with aria-describedby. Each message must say what is wrong, why, and how to fix it.
- On submit, move focus to the first field with an error, and never clear values the user has already entered.
- Don't mark required fields with color or an asterisk alone. Use the required attribute together with visible text.
- Add the standard autocomplete values to name, email, phone, and address fields (for example name for a single name field, or given-name and family-name when split, plus email, tel, street-address, postal-code).
- Don't block pasting or password managers on password fields. Remove any code that stops pasting, and set autocomplete="current-password" (new-password where people create a new one).
- If there is a CAPTCHA that asks users to read distorted text, propose an alternative authentication method.
- If there is a time limit, check whether it has a warning and a way to extend it.

Constraints
- Keep the submission logic and validation rules working exactly as they do now. If something has to change, explain why first and wait for my approval.

Show the code before and after for each field. At the end, walk through, step by step, how to complete each form with the keyboard alone.
```

## Chapter 14 — Announce screen changes

```text
Find every toast, snackbar, search result count, and form submission result. Put one empty role="status" region on the page from the start, and write only a short sentence into it, such as "Saved" or "12 results found". Don't wrap result lists or buttons in it.
For form errors, don't use that region. Link each error message to its field with aria-describedby and move focus to the first field with an error.
Then, every time the router changes the view, move focus to the new view's h1 (give it tabindex="-1" so it can take focus) and update document.title.
Don't add this to marketing banners or per-second counters.
```

## Chapter 14 — Audit and replace modals

```text
Audit every modal, popup, and other window that covers the page in this project, and fix what you find.

Step 1: Inventory and assessment
| Location | Purpose | Current implementation | Can be replaced with dialog | Reason |

Step 2: Checklist for each modal
- Does focus move into the modal when it opens?
- Do Tab and Shift+Tab stay off the page behind the modal? (With a native dialog, moving to browser controls such as the address bar is normal. Add your own focus cycling only to custom-built modals.)
- Does Esc close it?
- Does focus return to the element that opened it when the modal closes?
- Is the modal linked to its title with aria-labelledby?
- If it's built with dialog and showModal(), does it avoid adding role, aria-modal, and inert by hand? The browser provides them, so don't add them.
- Only if it's a custom-built modal: does it have role="dialog", aria-modal="true", and inert on the background?
- Does the close button have an accessible name such as "Close"?

Step 3: Fixes (after I approve)
- Replace every modal that can be replaced with a dialog element and showModal(). Keep the existing design.
- If clicking the backdrop used to close the modal, build that separately, because dialog doesn't do it by default. If there was a closing animation, tell me how to keep it before you change anything.
- For modals that are hard to replace, fix the checklist items above one by one.
- Unless the user's answer is strictly required, also suggest an alternative that handles it inside the page instead of a modal.

Show me the same checklist table before and after the changes.
```

## Chapter 15 — Mobile accessibility audit and fixes

```text
Audit this project for mobile accessibility and fix what you find.

What to check
1. Zoom restrictions in the viewport meta tag (user-scalable=no, maximum-scale)
2. Any setting, CSS, or script that locks screen orientation
3. Features that work only by drag, swipe, long press, or shake
4. Content that appears only on hover (tooltips, dropdowns, hidden buttons)
5. Touch targets smaller than 24x24 px and smaller than 44x44 px (below the recommended size), reported separately, along with targets that don't have enough space from their neighbors. A target under 24x24 px isn't automatically a violation. Check whether an exception applies: enough space around it, another control that does the same thing, a link inside a sentence, an unstyled browser control, or a size that is essential
6. Sections that cause horizontal scrolling

Report your findings in a table first, and wait for my approval before making changes.
| Item | Location | Problem | Proposed fix | Desktop impact |

Fix rules
- Remove the zoom restrictions. If removing them breaks the layout, tell me and propose a responsive fix.
- Don't remove gesture features. Add a simple tap alternative and keep the gesture as a shortcut.
- For anything that responds to shaking or tilting the device, also add a setting that turns that response off.
- Make hover content open on focus and on tap too, and let it stay open until it's dismissed.
- For touch targets, enlarge the area with padding instead of making the icons bigger.

For each fix, check whether it affects the desktop layout, and tell me before applying any fix that does.
```

## Chapter 16 — Three lines to stop the bleeding

```text
- Build clickable elements with <button> or <a href>. Never put onclick on a div or span.
- Give every image an alt attribute, and connect every input field to a label.
- Keep the contrast ratio between text and its background at 4.5:1 or higher.
```

## Chapter 16 — Accessibility diagnosis and repair plan

```text
Act as a consultant who diagnoses the accessibility of an existing web app and writes a repair plan.

Step 1: Diagnose
Scan the whole project and find issues in these categories:
fake buttons / meaningless alt text / color contrast / keyboard (focus indicator, focus order, keyboard traps) / forms (labels, errors) / modals / mobile (viewport, gestures) / document basics (lang, title, heading structure)

For each issue, fill in this table:
| Issue | Location | Shared component? | Severity | On a key journey? | Estimated scope |
- Severity: "blocker" means some users can't use the feature at all, "inconvenience" means they can use it but it's hard, and "cosmetic" is everything else.
- Key journeys are the paths tied directly to the purpose of the app, such as sign-up, sign-in, search, ordering, checkout, and contact.

Step 2: Group
Group the issues that come from the same cause.
Build the plan around the number of causes, not the number of symptoms.

Step 3: Repair plan
Sort the groups, starting with the ones where "key journeys, shared components, and blockers" overlap, and write a step-by-step plan. Limit each step to one component or one cause, and give each step its expected scope of change and how to verify it.

Do only the diagnosis and the plan for now. I'll approve the plan, and then we'll make the changes one step at a time.
```

## Chapter 17 — Verify with the accessibility tree

```text
Below is the information for one element, copied from the DevTools Accessibility pane.

[paste the role, name, and state here]

I intended this element to be "[e.g., an Add to Cart button]". Decide whether the tree matches what I intended.
Criteria:
- If the role is generic, it fails. Tell me which element it should be.
- If the name is empty, or is just a word like "button" or "link", it fails.
- If the state doesn't match what the code actually does (for example, aria-expanded is there but nothing toggles it), it fails.

For each failure, show me the code behind it and a fix.
After the fix, tell me what should change in the tree.
I'll check it again myself.
```

## Chapter 18 — Organize your test results

```text
Below is the output of an automated accessibility testing tool.
Don't fix anything yet. Just organize it.

[paste the tool output here]

1. Group the issues that come from the same cause. If 40 issues come from one button component, count them as 1.
2. Make a table by cause:
   | Cause | Issue count | Where it occurs | Shared component? | Severity |
3. Don't count "needs review" items as passes. Collect them separately and write one line for each on what I should check by eye.
4. Move anything on a key journey ([e.g., sign-up or checkout]) to the top.

When you're done, I'll decide which cause to fix first.
```

## Chapter 19 — Component accessibility review

```text
Role: web accessibility code reviewer.
Review the component below against WCAG 2.2 Level AA.

[paste your code here]

Output format
| Severity | Location | Issue | WCAG SC | Who is affected | Fix |

Review areas (check all five; don't skip any)
1. Keyboard: reaching, operating, order, traps
2. Name and role: what a screen reader announces, and whether the name fits
3. State: whether open/closed, selected, error, and loading states are also communicated in ways other than sight
4. Color and contrast: reliance on color alone, contrast ratio
5. Structure: heading levels, lists, form connections

Rules
- Prefer native HTML in your fixes. Use ARIA only where native HTML can't do the job.
- Mark all five areas as "Checked," including the ones where you found no issue.
- Put anything you aren't sure about in a separate "Needs human review" list, and say what I need to check.
- Report problems that seem to come from outside this code (global CSS, shared layout, parent components) separately, with the suspected location.
- Don't point out behavior that isn't in the code.
```

## Chapter 19 — Batch fixes from test results

```text
Here are my test results, either organized by cause with the prompt from Chapter 18 or copied straight from a testing tool. Now it's time to fix them.

[paste the results]

1. If the results aren't grouped by cause yet, group them first. I'll handle the causes that come from shared components first, so sort the causes in that order.
2. For each cause, propose a root-cause fix. Remove the cause instead of patching the symptoms one by one.
3. After I approve, fix one cause at a time, and for each fix, say which reported issues it resolves.
4. When everything is done, give me two lists: what to confirm in the re-test, and what the automated check can't confirm, so I need to look at it myself.

Constraints
- Don't refactor anything the testing tool didn't flag.
- Don't solve a problem by hiding it (overusing aria-hidden, excluding items from the check).
```

## Chapter 20 — Create an audit target list

```text
Analyze this project's page structure and build an accessibility audit target list.

1. List every route and sort the routes by template type. Merge pages that use the same template into one entry.
2. Propose a sample from these five groups:
   - Common pages: places every user passes through, such as home, sign-in, and search results
   - Core task, start to finish: every step of [your core task, e.g., booking a class]
   - One representative per type: one page per template, the one with the most complex content
   - States and variations: signed out and signed in, empty lists, error screens, mobile layouts
   - 2 or 3 random pages: chosen from those not picked above
3. Put the result in a table:
   | Type | URL | State to check | Why this sample |
4. Compare the list against the full set of routes, and tell me about any page that no type represents.

I'll reuse this list for future checks.
Also write one line on the rule for deciding whether a newly added page joins the sample.
```

## Chapter 21 — Set up accessibility linting

```text
Set up accessibility linting for this project. Find and install the right plugin for our stack, and promote the accessibility rules from warnings to errors. Record the issues that already exist in the codebase as exceptions so everything doesn't turn red at once. Only newly written code should trigger errors. Connect the linter so it runs automatically on save. When the setup is done, introduce one accessibility issue on purpose and show me that the linter catches it.
```

## Chapter 21 — Set up automated accessibility checks

```text
Set up automated accessibility testing for this project.

Before you start
Compare two testing tools that fit our stack. Compare them on setup difficulty, integration with our existing test setup, test coverage, and maintenance effort. Give me your recommendation and your reasons, then wait for me to choose before you go ahead.

What to set up
1. Write tests that run the checks on these pages: [your audit target list]
2. Run the checks automatically before deployment, and block the deployment if any new issue appears.
3. Record the existing issues in a baseline file, one entry per issue with its rule, page, and element. Fail the check when an issue appears that isn't in the file, even if the total hasn't gone up. Commit the baseline file to version control.
4. Save the results as a report that shows, for each issue, which page and which element it came from.
5. For anything that only appears after interaction (modals, tabs, error states), add tests that create that state first and then run the check.

Verification
When everything is set up, introduce one accessibility issue on purpose (an img with no alt attribute). Confirm that the check actually fails, then revert the change. A check that has never failed gives me no proof that it works.

Finally, summarize in three lines how to lower the baseline over time.
```

## Chapter 22 — From test to fix with MCP

```text
I've started the dev server locally. Test the order page at localhost:3000, group the issues by cause, and fix them. Then test again and confirm the count actually went down.
```

## Chapter 23 — Feed manual test results back to the AI

```text
I used a screen reader to do [core task] from start to finish.
Below is what I experienced, in order. I've written only what I heard and what happened to me. I haven't guessed at causes.

1. [e.g., the price wasn't read out in the product list]
2. [e.g., I changed the quantity and heard nothing at all]
3. [e.g., the checkout button was read only as "button"]
4. [e.g., an error appeared and focus jumped to the top of the page]

For each item
- Find the part of the code you suspect is the cause and give me the file and line.
- If there could be several causes, list them from most to least likely.
- Propose a fix for each, and after I approve, fix them one at a time.
- Tell me what to re-check with the screen reader after the fix.

Finally, if there's a rule that would keep these problems from coming back, suggest it as a sentence to add to my rules file.
```

## Chapter 24 — Shape the plan

```text
I want to build [e.g., a signup page for a one-day pour-over class at a neighborhood café]. Don't write any code yet. Summarize the plan on one page of requirements that covers:

1. The list of screens the site needs (if one page is enough, say so)
2. The one key journey every user must be able to complete
3. The content for each screen, down to headings, paragraphs, tables, and form fields
4. Every input we need from users, and the format of each

Wait for my approval before we move to the next step.
```

## Chapter 24 — Design the color palette

```text
Suggest a color palette with the feel of [e.g., a cozy neighborhood café].

- Give me three pairs: body text on background, accent color, and button color.
- Show the contrast ratio of each pair in a table.
- The body text pair must exceed 4.5:1. Large text and the UI components needed to recognize a control or its state must exceed 3:1.
- For any pair that falls short, suggest an alternative that keeps the hue and adjusts only the lightness.

Set the default body text size to at least 16px and touch targets to at least 44px.
```

## Chapter 24 — Generate the landing page

```text
Build a landing page for a one-day class signup. Use a single static HTML file with embedded CSS and no external libraries.

Content
- Class overview: title, description, instructor, and one photo of the class (a placeholder image is fine) with alt text
- Schedule, location, and class fee
- A table of session dates with spots left, marking a full date with the word "Full"
- Signup form: name, email address, preferred date, questions or notes
- When a valid form is submitted, show a confirmation message on the page that a screen reader announces. Nothing needs to be saved or sent yet.

Design
- Use this color palette, which I approved: [paste the palette table from the previous step]

User conditions
- A keyboard-only user must be able to get from arriving on the page to submitting the form without hitting a wall.
- A screen reader user must be able to hear the key class details in this order: what, when, where, and how much.
- Body text at least 16px, color contrast ratio at least 4.5:1, and touch targets at least 44px.
- Use a native HTML element for choosing the date, not a custom calendar.

Report when you're done
1. The list of accessibility measures you applied
2. An outline of the heading structure, indented, starting from h1
3. The Tab key focus order
4. Every color pair you used, with its contrast ratio
```

## Chapter 24 — Hand the check results over to be fixed

```text
Below is the automated check output for this page. Group the issues by root cause and fix them one at a time. After each fix, give me a one-line note on what you changed and why. Don't change the visual design. When you're done, tell me what I should check again.

[paste the check output here]
```

## Chapter 24 — Pre-launch check

```text
This is a pre-launch check. Review this project against the list below.
For each item, mark it OK, Problem, or Needs human review, and give me the results as a table. Don't change anything yet.

- Is every clickable element a button or an a element?
- Does every image have appropriate alt text (empty alt for decorative images)?
- Is every input connected to a label?
- Does the heading structure start at h1 and step down without skipping levels?
- Does the page have a lang attribute and a title?
- Is the focus indicator intact, with no CSS that removes it?
- Does the viewport setting allow zooming?
```

## Chapter 25 — Diagnosis

```text
Diagnose this whole project for accessibility.

Look for each of these types: fake buttons / meaningless alt text / color contrast / keyboard (focus indicator, focus order, keyboard traps) / forms (labels, errors) / modals / mobile (viewport, gestures) / document basics (lang, title, heading structure, landmarks)

For each issue, fill in this table:
| Issue | Location | Shared component? | Severity | On a key journey? |

Then group the issues that share a cause, and write a repair plan sorted so that the issues where "key journeys, shared components, and blockers" overlap come first. Limit each step to one cause.

Diagnosis only for now. I'll approve the plan, and then we'll fix things one step at a time.
```

## Chapter 25 — Fix one step at a time

```text
Carry out only Step 1 of the repair plan. First show me the list of files you will change, with the before and after of each change. Apply the change after I confirm. Don't touch any file that isn't in the plan.
```

## Chapter 25 — Build the new feature under the rules

```text
Build a reservation inquiry form. The fields are name, email, preferred date, and message. Follow these conditions:
- Give every field a visible label, connected with for and id. Don't use placeholder text in place of a label.
- Mark required fields with the text "(required)" inside the label, not with an asterisk.
- Show each error as text below its field, in one sentence that says what went wrong, why, and how to fix it. If the submission fails, keep what the user typed.
- Add the right autocomplete values to the name and email fields.
- Use a native input for the date, not a custom calendar.
- When a valid form is submitted, show a confirmation message on the page that a screen reader announces. Nothing needs to be saved or sent yet.
When you're done, tell me the Tab focus order.
```

## Chapter 26 — Pick the sample

```text
Analyze the page structure of this project and build an accessibility audit target list.

1. Sort the pages by template type.
2. Propose a sample from five groups: common pages / every step of the core tasks / one representative per type / states and variations (signed out and signed in, empty lists, error screens) / 2 or 3 random pages.
3. Put the result in a table with these columns: Type, URL, State to check, Why this page.
4. Flag the pages whose content changes often (news updates, banners, product lists). They'll be the first targets for scheduled checks.

I'll reuse this list in later cycles. Format it so I can save it as a file.
```

## Chapter 26 — Group sample results by root cause

```text
I'm going to paste the check results for my [N] sample pages, one after another. First pull out the root causes that repeat across pages, and map each cause to the template it comes from. Also count how many pages get better if I fix a single template.

[paste the results page by page]
```

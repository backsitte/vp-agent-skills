# The workflow that made the runs reliable

The skills explain **how** to change a diagram. This page explains **in what order**. It is the loop that turned slow, messy first attempts into changes that were right the first time. It works with one agent, or with several agents and a person.

## 1. Plan in text first

Write down the exact change before touching the project:
- the diagram (its internal name) and the project file;
- every element to add, rename or remove, with its final name;
- what must **not** change;
- the export path and format.

**Check every name against the source of truth** (the code, the requirements) before drawing. Most errors in the original runs were invented names in a plan, not drawing errors.

## 2. Preview the layout

For new or crowded diagrams, sketch the target layout first (an SVG or a list of `x, y, width, height` plus connector sides). The executing agent then copies positions instead of trying layouts in the tool.

Keep the preview honest about the tool: plain lines, no colours or arrowheads the tool will not keep, notes of at most 7 lines, and an empty bottom-right corner for the Community Edition watermark.

## 3. Draw on a copy, one diagram at a time

- Back up the project and work on a copy (see `visual-paradigm-xml`).
- **One diagram per step.** If the agent stops (quota, error), at most one diagram is lost.
- Write a short "done" note after each diagram, so a new session can resume.

## 4. Audit the real render

Compare the exported PNG with the plan and the source of truth:
1. every planned change is there, with the right names;
2. nothing else changed (compare with the previous image or XML);
3. readable: no overlaps, no cut-off rows, white background, watermark clear.

Use a **different** agent or person for the audit when possible. A fresh reviewer found problems that the drawing agent had marked as done.

## 5. Fix only what the audit lists, then re-check only those items

Do not re-run every check after a small fix. Re-check the items that changed.

## Rules that saved the most time

- **Close the project** in the editor before any script touches it. An open project can save over the change or keep a lock file.
- **Pull before editing shared files.** `.vpp` files cannot be merged, so two people editing copies of the same project lose work.
- **Prefer the XML route.** Use clicks only for what the importer cannot express.

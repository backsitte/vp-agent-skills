---
name: visual-paradigm-diagrams
description: Draw, repair, or export editable UML sequence diagrams and SysML Block Definition Diagrams in the Visual Paradigm Windows UI. Use for an open project's canvas, model specifications, palette tools, or interactive import and export.
---

# Visual Paradigm diagrams

Use the menu paths as a manual runbook or with the Windows computer-use capability available to the agent. The menus were observed in Visual Paradigm Community Edition 17.3. **Prefer [visual-paradigm-xml](../visual-paradigm-xml/SKILL.md) when the project can be closed**, especially for repeated exports, precise routing, or edits that need an XML diff. Use the UI for placement, native specifications, view-only deletion, or other operations the XML importer cannot express.

1. Verify the file path, active diagram, and whether the editor has unsaved changes. A copied project can show its original title. Let the user resolve unrelated dirty projects or required approval prompts. Keep a recoverable baseline and identify sibling diagrams that share the model.
2. Read the intended diagram or layout plan. Before drawing, identify existing actors and classifiers in Model Explorer. Use the [sequence workflow](references/sequence-diagrams.md) or [BDD workflow](references/block-definition-diagrams.md) as appropriate.
3. Keep keyboard focus on the intended canvas. After a zoom, scroll, modal, user action, or layout shift, observe the window again before clicking or dragging. In the Java canvas, screenshots often identified palette tools and popups more reliably than accessibility text. After a click or paste, refresh before repeating it.
4. Verify the work and any affected sibling diagrams before saving. For XML imports performed through the UI, resolve import failures before saving the candidate. With the canvas active, use `Ctrl+S` and confirm the dirty indicator clears or check the saved path and state.
5. Export through **Project → Export → Active Diagram as Image**. Choose **PNG with background** for a white diagram background, and confirm the output path independently of the title. Inspect the exported image at readable scale for clipped text, endpoint positions, note tails, and Community Edition watermark clearance. [Visual Paradigm export guide](https://www.visual-paradigm.com/support/documents/vpuserguide/124/131/6559_exportingact.html)

For automation, follow the current computer-use tool's initialization, permission, and takeover instructions. The actual environment governs whether the app can be controlled. A queued inspection worked in one session, while a different headless run could not satisfy an approval prompt. Reacquire the window after user takeover and inspect the saved state before resuming.

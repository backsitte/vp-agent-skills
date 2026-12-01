# Visual Paradigm run inventory

Observed from 24 November through 1 December 2026 on Windows. The inventory combines run checkpoints, retained scripts, and later audit fixes. Early interactive and inline commands were less fully recorded than the later staged runs. Script groups are identified by purpose because several reused the same filenames.

## Installed skills and agent tools

| What | Result | What it did |
|---|---|---|
| `visual-paradigm-diagrams` and its two references | Worked, with limits | Supplied known menu paths for participants, messages, fragments, BDD compartments, association ends, and image export. Useful for live diagnosis and small interactive edits. For bulk edits, coordinate-based clicking took longer and was more sensitive to viewport shifts and dialogs. |
| `computer-use` and native screenshot/input tooling | Partly worked | Used for live canvas work and inspection. The retained UI runbook records the Windows keyboard automation syntax. The Java canvas was often easier to inspect in screenshots than through accessibility text. One queued inspection reached an untitled window with no approval prompt. An earlier session could not proceed past an unrelated open, unsaved project. Availability and approvals depend on the session. |
| Codex tool orchestration | Worked | `functions.exec` invoked PowerShell through `exec_command`, waited for longer Java operations with `write_stdin`, and surfaced staged renders and crops via `view_image`. `apply_patch` maintained the scratch helpers. These tool names are specific to Codex and can be replaced by another agent's shell, editor and image viewer. |
| Layout notes and SVG/text previews | Worked as inputs | Provided shape bounds, route corridors, actor/message order and guard text. The VP PNG sometimes differed from the preview because of native font metrics, shapes, and routing. A preview could guide layout but could not serve as the editable model or final export. |
| Read-only Git and filesystem inspection | Worked | Used status, diffs, and file hashes to identify the correct base, check existing work, and verify published copies. Checkpoint logs and done files made multi-diagram runs resumable. |

## Native VP commands and Windows utilities

| What | Result | What it did |
|---|---|---|
| `ExportXML` and `com.vp.cmd.ExportXML` | Worked | Baseline and round-trip exports using `-simple -noimage`. A fresh directory made partial or stale XML easier to spot. An older-format VPP requested `-upgrade-project`. Applying it on a copy worked, and the original-version backup was kept. |
| `ImportXML` and `com.vp.cmd.ImportXML` | Worked for additive and scoped edits | Imported partial diagrams and model branches with `-skipProjectProperties`. Geometry-only changes could omit unchanged model definitions. Import merged by ID. Omitting elements kept them, and a type swap with the same ID could create a second view. A package move translated children and wires. A second targeted import restored the intended positions once the package had settled. |
| `ExportDiagramImage` and `com.vp.cmd.ExportDiagramImage` | Worked | Rendered the actual VP diagram using the internal diagram name and `-type png_with_background`. Supplied the basis for checking text, bounds, and connector routes. The Windows render could clip rows that were present in the model. |
| Bundled Java invocation from the install `bin` | Worked | The repeatable path started the vendor command classes headlessly with the installed libraries. It avoided copying launchers into the installation and avoided obsolete JVM options found in some batch wrappers. Some startup warnings were benign in these runs, but verification depended on freshly reopened XML and images. |
| PowerShell, .NET XML DOM, XPath, UTF-8, SHA-256 | Worked | Cloned and pruned XML, rekeyed models/views, fit boxes, routed edges, preserved notes, and verified snapshots. XML diffing was more reliable than trusting the import message. Nested duplicate IDs required owner-aware comparisons. |
| `System.Drawing`, PNG/JPEG encoders, image crops and pixel comparison | Worked | Kept native PNGs for visual inspection, added white outer space where needed, encoded required JPGs, and confirmed that small edits were confined to the intended pixels. Moving a block border exposed a label collision that needed a second render. |

The installation contained additional command scripts, including XMI and standalone format-conversion commands. They are outside the verified workflow. The tested upgrade was the `-upgrade-project` option on a staged copy.

## Retained helpers and experiments

| Scripts or helper family | Result | What it did |
|---|---|---|
| Early per-diagram inline PowerShell and XPath | Worked after render-driven corrections | Took backups, staged copies, updated properties and notes, resized blocks, nudged multiplicities, checked sibling diagrams, and exported. Some first candidates clipped rows or had connector overlaps. Exact prior commands are only available where retained in checkpoints or artifacts. |
| Multi-feature assembly helpers · `common.ps1`, `usecase.ps1`, `usecase2.ps1`, `logical.ps1`, `logical2.ps1`, `publish.ps1` | Worked after iterations | Built editable packages and views from known model and connector templates, assigned distinct IDs, parsed layout coordinates, rewired endpoints, and verified source hashes. Preview geometry needed native corrections around package headers and crossing corridors. |
| Combined-view layout repair · `workflow.ps1`, `usecase.ps1`, `logical.ps1` | Worked | Wrapped native commands, set waypoints and connector bounds, normalized known timestamp metadata for comparison, checked sibling diagrams, and verified image padding before publishing. The generic launcher in this repo derives from the command wrapper. |
| Focused BDD and sequence repairs · `logical.ps1`, `sequence.ps1`, `publish.ps1` | Worked | Updated individual attributes and message names and added a message using existing formats. Re-exported sibling diagrams and checked watermarks, file hashes, and the retained canvas scope. |
| Shared-source and typo update helpers · `edit.ps1`, `run.ps1`, `publish.ps1`, plus inline label nudges | Worked after corrections | Added editable source boxes and lifelines, fitted Windows-clipped rows, and corrected one multiplicity placement. A native render clipped connectors routed at negative coordinates. Importing the whole model also normalized unrelated values, so the final workflow kept only affected branches. |
| Multi-diagram redesign · `run.ps1`, `usecases.ps1`, `logical.ps1`, `sequence.ps1`, `finish.ps1` | Worked | Renumbered use cases, added shared operations/parts, rebuilt a 17-participant sequence with 40 messages, and verified exports. Reusing the right same-type IDs avoided duplicate sequence objects. The final script verified checkpoints, staged hashes, and the reserved image corner. |
| Audit follow-up · `fixes.ps1`, `fix-sequence.ps1`, plus inline crop and pixel checks | Worked | Snapped two connector starts, spaced nested fragments and message labels, and corrected operation formatting. Pixel checks showed the small local repairs were confined to the intended regions. The sequence check preserved all message names, action types, and guard text. |

The reusable pieces are the native XML workflow, the click runbook, and their shared verification checks. Layout sketches and PNG audits are included as workflow steps. They did not require a separate skill.

---
name: visual-paradigm-xml
description: Edit, verify, and export editable Visual Paradigm diagrams on Windows (tested) and macOS (untested) using the native project XML round trip. Use for scoped changes to a .vpp project (the editor may stay open; the work happens on a copy) when model identity, sibling diagrams, or repeatable image exports matter. Use visual-paradigm-diagrams for live canvas work.
---

# Visual Paradigm XML

Supports Windows (tested) and macOS (untested). Tested with Visual Paradigm Community Edition 17.3 on Windows and its bundled 64-bit Temurin Java 11.0.16.1. Visual Paradigm's CLI launchers use the installation's bundled Java runtime and libraries. Verify the available commands on other builds. [Visual Paradigm command-line guide](https://www.visual-paradigm.com/support/documents/vpuserguide/124/255_commandlinei.html)

## Stage and import

**Before you start, tell the user (one short message):** "Please save your work in Visual Paradigm now. While I work, do not press Save on this project in Visual Paradigm. When I finish, close and reopen the project (or choose Reload) before you edit it again. Otherwise the editor's old in-memory version can overwrite my changes." Repeat the reopen reminder in your final message.

1. Establish the exact file path, internal diagram name, expected model changes, and export path. A copied project's title can retain the original name. Identify any sibling diagrams that display or reference a shared model element you will edit.
2. Save your work in Visual Paradigm. The editor may stay open on the original: it locks that file (e.g. `.Order.vpp.lck`), and you never run the commands on it. Make sure the working copy has no lock. Never delete a lock to get around it; that leaves the editor with stale in-memory state. Close the project in the editor only right before you copy the verified result back over the original (step 5), then reopen it.
3. Keep an independent backup and record the original's SHA-256. Make a separate writable copy. Export all diagrams from that copy for a baseline, keeping the XML and any accompanying files together. Use a fresh directory for each export.
4. Edit a copy of the XML. Keep the target diagram by ID and the model branches required for its edits. For geometry-only edits, existing models can usually be referenced without importing them. Use a known-good element from the same project and VP version as a template. Read [model and view XML](references/xml-structure.md). To create a new diagram, read [building a new diagram](references/new-diagram.md) first.
   Build `edit.xml` by copying the `<Project>` root element with all its attributes (keep `Xml_structure="simple"`, `ExporterVersion` and `UmlVersion`) from the baseline `project.xml`. Leave out `<ProjectInfo>` when you import with `-skipProjectProperties`. Include only the edited branches: the `<Models>` branch you change (with the full `ModelChildren` of each changed owner) and, for layout changes, the target diagram. The `data.zip` next to the export is only needed to keep embedded resources. Save the file as UTF-8 without BOM.
5. Import into the working copy and reopen it via a fresh export. To publish, check the original's hash is unchanged, close it in the editor, copy the working copy over it and reopen. Read [verification and recovery](references/verification.md) before publishing.

## Tested commands

Prepare the working VPP and empty `before` and `after` folders first. Run the import only after preparing and inspecting `edit.xml`.

```bash
python scripts/vp.py export-xml --project vp-work/Order-working.vpp --path vp-work/before
# Prepare and validate vp-work/edit.xml before running this import.
python scripts/vp.py import-xml --project vp-work/Order-working.vpp --path vp-work/edit.xml
python scripts/vp.py export-xml --project vp-work/Order-working.vpp --path vp-work/after
python scripts/vp.py export-png --project vp-work/Order-working.vpp --path vp-work/Order.png --diagram "Place Order"
```

Under the hood, `vp.py` runs Visual Paradigm's bundled Java with `-simple` (the XML form used in the references), `-noimage` (skips diagram raster exports in that pass), `-skipProjectProperties` (preserves project-level settings during import), `-diagram` (exact internal diagram name), and `png_with_background` (uses the diagram's background, so verify it is white when requested). Check the actual output location and content on your version. [XML commands](https://www.visual-paradigm.com/support/documents/vpuserguide/124/255/7349_exportingand.html) [Image command](https://www.visual-paradigm.com/support/documents/vpuserguide/124/255/7347_exportingdia.html)

[vp.py](scripts/vp.py) (Python 3.9+, standard library only) runs one stage at a time and checks for fresh output. Arguments: `export-xml|import-xml|export-png`, `--project` (a working copy without a `.lck` lock), `--path`, `--diagram` (internal name, `export-png` only), optional `--vp-home` (default: newest `Visual Paradigm*` under `%ProgramFiles%` on Windows or `/Applications/Visual Paradigm*.app` on macOS) and `--upgrade-project` (for an older project format, on a copy only). `export-xml` needs a new or empty folder; `export-png` needs an existing folder and a `.png` path that does not exist yet.

## Decide when to switch routes

XML import merged by identity in the tested version. Omission left old views, messages, and stereotypes in place. A tag change with the same ID could keep the old model and create a second view. Use a supported UI operation for deletion or type conversion that the importer cannot express. Try uncertain changes on a disposable copy, then re-export and resume with the verified state. Use [the click-route skill](../visual-paradigm-diagrams/SKILL.md) when a live model, exact tool behavior, unresolved attachment, or confirmation dialog requires the canvas.

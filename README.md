# vp-agent-skills

*Edit Visual Paradigm diagrams without touching the mouse. Keep the `.vpp` editable.*

[![License: MIT](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)
[![Works with: Codex · Claude Code · Gemini](https://img.shields.io/badge/works%20with-Codex%20%C2%B7%20Claude%20Code%20%C2%B7%20Gemini-222222?style=flat-square)](#install)

Two skills that teach an AI coding agent to edit **Visual Paradigm** UML and SysML diagrams on Windows (tested) and macOS (untested) — use case diagrams, SysML Block Definition Diagrams, and UML sequence diagrams.

Instead of drawing a dead picture from scratch or playing whack-a-mole in a Java GUI, the agent drives Visual Paradigm's own headless command-line tools (`ExportXML`, `ImportXML`, `ExportDiagramImage`) through its bundled Java runtime. Your `.vpp` stays a real, editable Visual Paradigm project. And when the XML importer hits a wall (deletions, type changes, confirmation dialogs), the second skill falls back to the exact UI menu paths.

> [!WARNING]
> **Do not press Save in Visual Paradigm while the agent works on that project, or in a window that still shows the old version.**
> The editor keeps the project in memory. If you save it after the agent copies its result back, the old version overwrites the agent's changes.
> Safe order: save your work → let the agent finish → close and reopen the project (or choose *Reload* if Visual Paradigm asks) → then edit again.

## Before / after

**Before:** open Visual Paradigm, hunt through context menus and specification dialogs, fight inline rename, resize a box, nudge a connector, export PNG, spot a clipped row, repeat. Hundreds of clicks, one misdrag away from wrecking half the canvas.

**After:** run 4 headless commands on a working copy with [`vp.py`](skills/visual-paradigm-xml/scripts/vp.py). The `.vpp` stays editable, and the last step hands you a real Visual Paradigm PNG to inspect.

```bash
python skills/visual-paradigm-xml/scripts/vp.py export-xml --project work/Shop.vpp --path work/before
# edit a pruned copy of work/before/project.xml -> work/edit.xml
python skills/visual-paradigm-xml/scripts/vp.py import-xml --project work/Shop.vpp --path work/edit.xml
python skills/visual-paradigm-xml/scripts/vp.py export-xml --project work/Shop.vpp --path work/after
python skills/visual-paradigm-xml/scripts/vp.py export-png --project work/Shop.vpp --path work/order.png --diagram "Place Order"
```

A minimal `edit.xml` copies the `<Project>` root attributes from the baseline `project.xml`, drops `<ProjectInfo>` (imported with `-skipProjectProperties`), keeps the original `Id`, and includes only the changed branch (saved as UTF-8 without BOM):

```xml
<Project Xml_structure="simple" ExporterVersion="..." UmlVersion="...">
  <Models>
    <!-- owning model element from baseline project.xml (keep its Id and full ModelChildren) -->
    ...
      <ModelChildren>
        <Attribute Id="original-id" Name="customerId" />
      </ModelChildren>
    ...
  </Models>
</Project>
```

## How it works

One ladder, every time. No guessing, no editing the original in place.

1. **Save your work** in Visual Paradigm. The editor can stay open: the scripts never touch the file it has open.
2. **Copy it.** Keep an independent backup, record the original's SHA-256, and work only on a writable copy.
3. **ExportXML.** Run `ExportXML` (`-simple -noimage`) into a fresh empty folder for the baseline `project.xml`.
4. **Edit.** Build a pruned `edit.xml` with the .NET XML DOM (UTF-8, no BOM), preserving IDs and including only the branches you changed.
5. **ImportXML.** Merge `edit.xml` into the working `.vpp` with `-skipProjectProperties`.
6. **Render PNG.** Run `ExportDiagramImage` (`-type png_with_background`) on the target diagram — and any affected sibling diagrams.
7. **Check.** Re-export XML to diff against the baseline (ignoring `PmLastModified`) and inspect the rendered PNG for clipped rows, label collisions, and watermark clearance.
8. **Copy back.** Check that the original's SHA-256 still matches (nobody saved it meanwhile), close that project in the editor, copy the verified `.vpp` and PNG over it, then reopen it.

For multi-diagram runs, see [`docs/WORKFLOW.md`](docs/WORKFLOW.md) (plan → preview → draw → audit). For what worked, partly worked, and failed in real runs, see [`docs/INVENTORY.md`](docs/INVENTORY.md).

## Install

Install **both skills together** — they link to each other.

1. **Claude Code** (run as two separate prompts):

```text
/plugin marketplace add backsitte/vp-agent-skills
/plugin install visual-paradigm@vp-agent-skills
```

2. **Codex:**

```bash
codex plugin marketplace add backsitte/vp-agent-skills
codex plugin add visual-paradigm@vp-agent-skills
```

3. **Any other agent:**

```bash
npx skills add backsitte/vp-agent-skills
```

4. **Manual:** copy both folders under `skills/` (`visual-paradigm-xml` and `visual-paradigm-diagrams`) into your agent's skills folder (for example `~/.claude/skills/` or `~/.agents/skills/`).

That was it. Save your work in Visual Paradigm (it can stay open, but **do not save that project again until you have reopened it** after the agent finishes), then try a first prompt:

> Use the `visual-paradigm-xml` skill: in `Shop.vpp`, diagram `Place Order`, rename the block `Client` to `Customer`, then export the diagram as PNG.

## Update / uninstall

- **Update:** re-run `npx skills add backsitte/vp-agent-skills` or replace both folders in your agent's skills directory.
- **Uninstall:** remove `visual-paradigm-xml` and `visual-paradigm-diagrams` from your agent's skills directory.

## Skills

| Skill | When to use | What it does |
|---|---|---|
| [`visual-paradigm-xml`](skills/visual-paradigm-xml/SKILL.md) | **First choice.** Batch or scripted changes; Visual Paradigm can stay open. | Headless round trip (`ExportXML` → edit → `ImportXML` → `ExportDiagramImage`) via [`vp.py`](skills/visual-paradigm-xml/scripts/vp.py), plus XML structure and verification guides. |
| [`visual-paradigm-diagrams`](skills/visual-paradigm-diagrams/SKILL.md) | The project must stay open, or the change needs the editor (deletions, type changes, dialogs). | Exact Windows UI menu paths for SysML Block Definition Diagrams and UML sequence diagrams, for a person or an agent with computer use. |

## Tested on

- **Environment:** Windows, Visual Paradigm **Community Edition 17.3**, bundled 64-bit Temurin Java 11 (`11.0.16.1`), Python 3.9+ (standard library only).
- **Agents:** **Codex** (full multi-diagram runs across use case, BDD, and sequence diagrams), **Claude Code** (a cold test on Sonnet: built a new block definition diagram from scratch, verified it, 3 attempts; its findings are now in the skill) and **Gemini** (a cold test: applied one change on a sample project and verified it). Export, import, and PNG render were also verified by hand on Windows.
- **Not yet tested:** other Visual Paradigm editions and versions, macOS, and Linux. Feedback and pull requests are welcome.

## Limits

- **A stale editor window can undo the agent's work.** Saving a project in Visual Paradigm after the agent copied its result back writes the old in-memory version over it. Reopen the project first.
- **`ImportXML` merges by ID.** Leaving an element out of `edit.xml` does not delete it, and changing a tag type under the same ID can keep the old model and create a second view. Use the UI skill for deletions and type conversions.
- **Shared models update everywhere.** Editing a shared model element changes every sibling diagram that displays it. Re-check sibling diagrams.
- **Windows rendering quirks.** Font metrics can clip the last row of a box even when the XML contains it, and Community Edition stamps a watermark in the bottom-right corner. Always look at the rendered PNG.
- **Noisy Java stderr and sidecars.** Java prints harmless `illegal reflective access` warnings (the exit code and fresh output files are the real check), and VP operations can drop `.vpp.bak_*` or `.vbak` backups next to a project.
- **Keep project data out of this repo.** `.vpp`, XML, and PNG files belong in your own working directory.

## FAQ

**Does Visual Paradigm need to be open?**
No, but it can stay open — every real run was done with Visual Paradigm open, often on the same project. It must be *installed* (the script calls its bundled Java runtime and CLI classes under `%ProgramFiles%\Visual Paradigm*`). The trick is the working copy: the editor locks the file it has open (`.lck`), the scripts only touch the copy. The one moment that matters is the copy back: close that project in the editor first, otherwise it keeps the old version in memory and can save it over your update.

**Is Community Edition enough?**
Yes. Everything here was built and tested on Visual Paradigm Community Edition 17.3. Exported PNGs carry the Community Edition watermark in the bottom-right corner, so keep artwork clear of it.

**Does it work on macOS or Linux?**
Untested. `vp.py` is cross-platform (Python 3.9+, standard library only) and includes a macOS `/Applications/Visual Paradigm*.app` lookup, but it has not been tested on macOS or Linux yet. The UI runbook (`visual-paradigm-diagrams`) is Windows-only. Feedback and pull requests are welcome.

**Does it delete elements?**
Not via XML. `ImportXML` merges by ID, so omitting a node leaves it right where it is. Delete elements or convert types in the Visual Paradigm UI on a staged copy, then re-export and continue the XML loop.

**Is my project safe?**
Follow the ladder and yes. `vp.py` refuses to run on a file that has a `.lck` lock (a file open in the editor), and it only touches the file you pass to it — so pass a working copy, never the original. You keep an independent backup, hash the original with SHA-256, edit a working copy, check both the re-exported XML and rendered PNG, and copy back only when the original hash still matches.

## License

[MIT](LICENSE). Visual Paradigm is a trademark of Visual Paradigm International. This project is not affiliated with it. Visual Paradigm itself, including the Community Edition, is subject to its own license terms.

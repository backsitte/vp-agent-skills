# Visual Paradigm skills for AI agents

Edit **Visual Paradigm** UML and SysML diagrams with an AI coding agent. With the XML route there is no clicking in the GUI, and the diagrams stay **editable** in the `.vpp` project.

Two skills, built from real runs that changed dozens of use case diagrams, block definition diagrams (BDD) and sequence diagrams in a university modelling project:

| Skill | Use it when | How it works |
|---|---|---|
| [`visual-paradigm-xml`](skills/visual-paradigm-xml/SKILL.md) | **First choice.** You can close the project in Visual Paradigm. | Headless round trip with Visual Paradigm's own command-line tools: export the project XML → edit it → import it → render a PNG to check. |
| [`visual-paradigm-diagrams`](skills/visual-paradigm-diagrams/SKILL.md) | The project must stay open, or the change needs the editor (deletions, type changes, confirmation dialogs). | A runbook of the exact menu paths for the canvas, for an agent with computer use or for a person. |

## Why the XML route

- **No GUI needed.** Visual Paradigm must be installed, but the window can be closed. The commands use its bundled Java runtime.
- **Fast and repeatable.** One script call per step instead of hundreds of clicks.
- **Safe.** You work on a copy, re-export to check, and copy back only a verified file.
- **Checkable.** Every change ends with a real Visual Paradigm render, not a guess.

## Quick start

1. **Install the skills** for your agent (Windows, PowerShell):

   ```powershell
   git clone https://github.com/backsitte/vp-agent-skills.git
   # Codex: .codex\skills   ·   Claude Code: .claude\skills
   foreach ($dir in "$env:USERPROFILE\.codex\skills", "$env:USERPROFILE\.claude\skills") {
       New-Item -ItemType Directory -Force -Path $dir | Out-Null
       Copy-Item -Recurse -Force vp-agent-skills\skills\* $dir
   }
   ```

   Install **both skills together**: they link to each other. Other agents: copy the `skills` folders where the agent loads skills, or point it at the `SKILL.md` files. They are plain Markdown and PowerShell.

2. **Save and close** the project in Visual Paradigm.
3. **Ask your agent**, for example: *"Use the visual-paradigm-xml skill: in `Shop.vpp`, diagram `Place Order`, rename the block `Client` to `Customer`, then export the diagram as PNG."*

The helper script can also be used by hand (from the repo folder, on a copy of your project):

```powershell
$s = '.\skills\visual-paradigm-xml\scripts\Invoke-Vp.ps1'
& $s -Action ExportXml -Project .\work\Shop.vpp -Path .\work\before            # project.xml
# … edit a copy of the XML …
& $s -Action ImportXml -Project .\work\Shop.vpp -Path .\work\edit.xml
& $s -Action ExportPng -Project .\work\Shop.vpp -Path .\work\order.png -Diagram 'Place Order'
```

## Tools involved

- **Visual Paradigm Desktop** and its command-line classes `ExportXML`, `ImportXML` and `ExportDiagramImage` (in `%ProgramFiles%\Visual Paradigm CE <version>\scripts`, run through the bundled Java)
- **PowerShell** and the .NET XML DOM for the edits, and SHA-256 hashes for the before/after checks
- **A PNG viewer**, or an agent that can read images, to inspect each render
- Optional: **computer use** for the click route

## Tested on

- Windows, Visual Paradigm **Community Edition 17.3**, bundled Temurin Java 11, Windows PowerShell 5.1 and PowerShell 7
- Agents: **Codex** (all real runs) and **Gemini** (a cold test: it read only this repo, made one change on a sample project and verified it). The script was also re-run by hand: export, import and render all work.
- **Not yet tested:** Claude Code running the full workflow, other Visual Paradigm editions and versions, macOS and Linux. Feedback and pull requests are welcome.

## Limits

- `ImportXML` **merges by ID**. Leaving an element out of the XML does not delete it. Deletions and type changes still need the editor (see the skill).
- Edits to a **shared model element** also appear in every other diagram that shows it. Check the sibling diagrams.
- Windows text metrics can cut off the last row of a box in the export. The Community Edition adds a **watermark** at the bottom right. Always look at the rendered PNG.
- Java prints "illegal reflective access" warnings. They are harmless.
- `.vpp`, XML and PNG files are your project data. Keep them out of this repo.

## More

- [`docs/INVENTORY.md`](docs/INVENTORY.md): every tool and script that was tried in the original runs, with what worked, what worked partly and what failed.
- [`docs/WORKFLOW.md`](docs/WORKFLOW.md): the plan → preview → draw → audit loop that made multi-diagram changes reliable.

## License

[MIT](LICENSE). Visual Paradigm is a trademark of Visual Paradigm International. This project is not affiliated with it. Visual Paradigm itself, including the Community Edition, is subject to its own license terms.

---
name: visual-paradigm-xml
description: Edit, verify, and export editable Visual Paradigm diagrams on Windows using the native project XML round trip. Use for scoped changes to a .vpp project (the editor may stay open; the work happens on a copy) when model identity, sibling diagrams, or repeatable image exports matter. Use visual-paradigm-diagrams for live canvas work.
---

# Visual Paradigm XML

Tested with Visual Paradigm Community Edition 17.3 on Windows and its bundled 64-bit Temurin Java 11.0.16.1. The Windows launchers are under `%ProgramFiles%\Visual Paradigm CE <version>\scripts`. They use the bundled `jre\bin\java.exe` and installation libraries. Verify the available commands on other builds. [Visual Paradigm command-line guide](https://www.visual-paradigm.com/support/documents/vpuserguide/124/255_commandlinei.html)

## Stage and import

**Before you start, tell the user (one short message):** "Please save your work in Visual Paradigm now. While I work, do not press Save on this project in Visual Paradigm. When I finish, close and reopen the project (or choose Reload) before you edit it again. Otherwise the editor's old in-memory version can overwrite my changes." Repeat the reopen reminder in your final message.

1. Establish the exact file path, internal diagram name, expected model changes, and export path. A copied project's title can retain the original name. Identify any sibling diagrams that display or reference a shared model element you will edit.
2. Save your work in Visual Paradigm. The editor may stay open on the original: it locks that file (e.g. `.Order.vpp.lck`), and you never run the commands on it. Make sure the working copy has no lock. Never delete a lock to get around it; that leaves the editor with stale in-memory state. Close the project in the editor only right before you copy the verified result back over the original (step 5), then reopen it.
3. Keep an independent backup and record the original's SHA-256. Make a separate writable copy. Export all diagrams from that copy for a baseline, keeping the XML and any accompanying files together. Use a fresh directory for each export.
4. Edit a copy of the XML. Keep the target diagram by ID and the model branches required for its edits. For geometry-only edits, existing models can usually be referenced without importing them. Use a known-good element from the same project and VP version as a template. Read [model and view XML](references/xml-structure.md). To create a new diagram, read [building a new diagram](references/new-diagram.md) first.
   Build `edit.xml` by copying the `<Project>` root element with all its attributes (keep `Xml_structure="simple"`, `ExporterVersion` and `UmlVersion`) from the baseline `project.xml`. Leave out `<ProjectInfo>` when you import with `-skipProjectProperties`. Include only the edited branches: the `<Models>` branch you change (with the full `ModelChildren` of each changed owner) and, for layout changes, the target diagram. The `data.zip` next to the export is only needed to keep embedded resources. Save the file as UTF-8 without BOM.
5. Import into the working copy and reopen it via a fresh export. To publish, check the original's hash is unchanged, close it in the editor, copy the working copy over it and reopen. Read [verification and recovery](references/verification.md) before publishing.

## Tested commands

The PowerShell commands below mirror the Windows launchers without changing the installation. Prepare the working VPP and empty `before` and `after` folders first. Run the import only after preparing and inspecting `edit.xml`.

```powershell
$vp = Join-Path $env:ProgramFiles 'Visual Paradigm CE 17.3'
$work = (Resolve-Path '.\vp-work').Path
$project = Join-Path $work 'Order-working.vpp'
Push-Location (Join-Path $vp 'bin')
try {
    & "$vp\jre\bin\java.exe" '-Xmx1024m' '-Djava.awt.headless=true' -cp '.;../lib/*;../ormlib/*' com.vp.cmd.ExportXML -project $project -out "$work\before" -simple -noimage
    if ($LASTEXITCODE -ne 0) { throw 'Baseline export failed' }

    # Prepare and validate edit.xml before running this import.
    & "$vp\jre\bin\java.exe" '-Xmx1024m' '-Djava.awt.headless=true' -cp '.;../lib/*;../ormlib/*' com.vp.cmd.ImportXML -project $project -file "$work\edit.xml" -skipProjectProperties
    if ($LASTEXITCODE -ne 0) { throw 'Import failed' }

    & "$vp\jre\bin\java.exe" '-Xmx1024m' '-Djava.awt.headless=true' -cp '.;../lib/*;../ormlib/*' com.vp.cmd.ExportXML -project $project -out "$work\after" -simple -noimage
    if ($LASTEXITCODE -ne 0) { throw 'Verification export failed' }

    & "$vp\jre\bin\java.exe" '-Xmx1024m' '-Djava.awt.headless=true' -cp '.;../lib/*;../ormlib/*' com.vp.cmd.ExportDiagramImage -project $project -out "$work\Order.png" -diagram 'Place Order' -type png_with_background
    if ($LASTEXITCODE -ne 0) { throw 'Diagram render failed' }
} finally {
    Pop-Location
}
```

`-simple` selects the XML form used in the references and `-noimage` skips diagram raster exports in that pass. `-skipProjectProperties` preserves project-level settings during import. `-diagram` takes the exact internal diagram name. `png_with_background` uses the diagram's background, so verify it is white when requested. A file path for a single image worked on the tested build. Check the actual output location and content on your version. [XML commands](https://www.visual-paradigm.com/support/documents/vpuserguide/124/255/7349_exportingand.html) [Image command](https://www.visual-paradigm.com/support/documents/vpuserguide/124/255/7347_exportingdia.html)

[Invoke-Vp.ps1](scripts/Invoke-Vp.ps1) runs one stage at a time and checks for fresh output. Parameters: `-Action ExportXml|ImportXml|ExportPng`, `-Project` (a working copy without a `.lck` lock), `-Path`, `-Diagram` (internal name, `ExportPng` only), optional `-VpHome` (default: the newest `Visual Paradigm*` folder under `%ProgramFiles%`) and `-UpgradeProject` (for an older project format, on a copy only). `ExportXml` needs a new or empty folder; `ExportPng` needs an existing folder and a `.png` path that does not exist yet. It works on Windows PowerShell 5.1 and PowerShell 7; on a locked-down machine run it with `powershell -ExecutionPolicy Bypass -File …`. The vendor `.bat` wrappers depend on their working directory. Launch them as documented for the installed version or use the bundled Java invocation above.

## Decide when to switch routes

XML import merged by identity in the tested version. Omission left old views, messages, and stereotypes in place. A tag change with the same ID could keep the old model and create a second view. Use a supported UI operation for deletion or type conversion that the importer cannot express. Try uncertain changes on a disposable copy, then re-export and resume with the verified state. Use [the click-route skill](../visual-paradigm-diagrams/SKILL.md) when a live model, exact tool behavior, unresolved attachment, or confirmation dialog requires the canvas.

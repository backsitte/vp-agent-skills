# Verify and publish a Visual Paradigm XML edit

1. Inspect command output and require fresh expected artifacts. Exit code zero alone is insufficient. Verify the XML parses and contains the requested diagram. Inspect the actual output location if the renderer chose a different filename.
2. Compare the candidate's **re-export** to the baseline and separately to the intended edit. Check diagram IDs, model/view identities, counts, labels, endpoint references and coordinates, association-end values, message order, action types, and guard text as applicable. Compare unaffected sibling diagrams and shared model branches. Normalize only identified serialization differences, such as a `PmLastModified` timestamp or equivalent numeric formatting.
3. Inspect the native PNG at full resolution. Zoom into last property rows, multiplicities, labels above arrows, note tails, fragment guards, and the watermark area. For a small edit, a before/after pixel diff or crop is a useful scope check when export scale and alignment match. For very long message captions, widen spacing rather than shortening required names. In one tested sequence, 58 px between fragment tops separated guard text that collided at 36 px.
4. Before copying back, confirm the editor is closed, no lock is present, and the original's SHA-256 matches the pre-edit hash. Keep the pre-edit VPP and previous export as rollback copies. Publish the exact candidate and verified image to their intended paths, then compare their hashes to the staged artifacts. If another writer changed the source, rebase the edit on the new baseline.

## Failure modes from real runs

| Symptom | Recovery |
|---|---|
| Source or destination has a `.lck` | Identify the owning editor and let the user resolve any unsaved state. A closed file may still have a stale lock, and an open app might not hold a read/write handle continuously. Leave the lock and open editor's copy in place until the session is resolved. |
| Old project format | On the tested build, the command requested `-upgrade-project`. Use it only on a staged copy and with authorization to publish an upgraded file. Keep an independent pre-upgrade backup. |
| `.vpp.bak_*` appears next to the file | Native VP operations may write sidecar backups, and upgrades can create `.vbak`. Some runs produced a backup during an otherwise read-only export on a copy. Stage in a dedicated directory and keep explicit backups. |
| Negative coordinates or fit-to-content bounds cut the edge | Move the layout into positive coordinates and inspect the entire render. Keep artwork out of the lower-right watermark area. White outer padding can preserve native scale when a delivery format calls for margins. Keep the watermark visible and uncropped. An 80 px footer and a 300 × 80 px reserve were project-specific checks. |
| Box rows clip on Windows even though the XML contains them | Grow the relevant box into available space or adjust its local font size if the corridor is tight. Check the final row and neighboring boxes, then correct endpoints and labels moved by the resize. |
| Note or message label hides a guard, border, or activation | VP can paint an opaque caption over the drawing. Increase the gap between guards and the next message or fragment. Give long delivery labels enough space between sender and receiver and check the first and last characters. |
| A label appears wrong after successful import | Inspect the stored model value and displayed label. A stale caption, duplicate view, an already-open editor, or appended operation parentheses can explain the mismatch. Compare the re-export and the freshly rendered image. |
| XML import leaves old nodes after omission or type replacement | Treat the importer as a merge. Reuse IDs for the same types where appropriate. Use model/view deletion or conversion in VP on the staged copy when necessary, then regenerate the patch against that state. Removing a superseded participant can remove attached messages. Preserve and reimport required relationships and verify them. |
| Vendor launcher fails in PowerShell or a sandbox | Use the bundled Java executable, run from the installation's `bin`, and pass arguments separately. Startup and permission warnings occurred on some successful runs. Check that the intended copy reopened and produced fresh, correct XML and PNG artifacts. Respect the environment's access controls. |

PNG with background retains the native background color. Community Edition branding is expected in the tested exports. If JPG is required, a white native PNG converted once with a high-quality JPEG encoder worked. Keep the editable VPP as the source of truth.


## Two snippets that save time

```powershell
# Save edit.xml as UTF-8 without BOM (Windows PowerShell 5.1 defaults differ)
$w = [Xml.XmlWriter]::Create($path, [Xml.XmlWriterSettings]@{ Encoding = [Text.UTF8Encoding]::new($false); Indent = $true })
$xml.Save($w); $w.Close()

# Compare two exports while ignoring the timestamp every save changes
$norm = { param($f) (Get-Content $f -Raw) -replace 'PmLastModified="[^"]*"', '' }
Compare-Object ((& $norm $before) -split "`n") ((& $norm $after) -split "`n")
```

## Lessons from a cold test

- Also ignore indentation whitespace between tags: an unchanged element can differ only in whitespace after a re-export.
- New elements come back with new IDs. Match them by name and owner.
- `-noimage` exports compare sibling diagrams by XML only. If you want a pixel check, render the siblings with `ExportPng` before and after.
- Visual Paradigm leaves `*.vpp.bak_*` files next to a project it saved. Delete only the sidecars you created, never the user's.
- Java prints "illegal reflective access" warnings. They are harmless; check the exit code and the output file.

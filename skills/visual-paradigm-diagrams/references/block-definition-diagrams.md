# SysML Block Definition Diagrams in the Windows UI

## Reuse and inspect blocks

- Find the authorized view in **Diagram Navigator → SysML → Block Definition Diagram**. Use **Open Specification** to distinguish model elements with the same label. If a desired block already exists, drag that Model Explorer item to the canvas.
- Check the stored members before adding a missing one. A disabled compartment or undersized box can hide existing rows. Enable the appropriate compartment and resize within available space. Verify the last row in the exported image, then check connector ends and multiplicity labels.
- A presentation change is view-specific. Model attributes, operations, parts, and some association-derived references can affect every diagram that shows the block. When removing a view of a shared model, read the full deletion dialog and choose **Delete from View** if that is the intended operation.

## Add or rename members

| Desired member | Working UI path |
|---|---|
| Plain property or operation | Right-click the block → **Add → Property** or **Operation**. Enter and verify one member at a time. A multiline paste can become one malformed member. |
| Typed part or reference | Right-click → **Add → Part Property** or **Reference Property**. In the type selector, clear an incorrect preselection and select the intended block. |
| Rename a typed member | If inline edit opens, press **Esc**. Open the owning block's **Specification**, locate the member, and edit its **Name** there. Verify the type and the parts or references compartment. Inline renaming can reparse the member into ordinary properties. |

If an empty compartment or apparent `{unique}` row has no matching member in the specification, check presentation options before deleting anything. Hiding an empty compartment worked where there was no underlying property to remove.

## Associations and stereotypes

- Draw **Association** between the intended blocks. Right-click near one endpoint → **Multiplicity**, then set and verify the other end independently. Open the association specification for ambiguous direction, ownership, or navigability.
- After resizing a block, inspect attachments at the boundary and any label near the border. Move a multiplicity beside its own connector end when the box or line covers it.
- Associations can expose reference rows on sibling diagrams. Try per-view presentation options before changing the underlying model. Some compartment options only toggle the entire category.
- Assign an existing role from the **Stereotypes** context menu. Hide redundant `block` text when the established style calls for it. Inspect the deselected canvas and match formatting to a neighboring element of the same role.

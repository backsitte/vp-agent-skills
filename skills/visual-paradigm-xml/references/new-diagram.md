# Building a new diagram from scratch

Tested with a fresh agent that built a SysML block definition diagram (4 blocks, 4 associations) in an existing project. These rules made the difference between attempt 1 and a correct render.

1. **Start from a template of the same type.** Copy the attributes of an existing diagram of the same kind, then change `Id`, `Name` and the dates. Put your new `Shapes` and `Connectors` inside it.

   If the project has no diagram or element of the type you need, start from [bdd-example.xml](bdd-example.xml) for a BDD. Copy the entire `<Project>` opening tag from your baseline `project.xml`. Reuse the baseline IDs for the `relationships` and `Association` containers if they exist. If the project already has a `block` stereotype, delete the example's `<Stereotype>` and point every `Idref` at the project's one. Visual Paradigm assigns new IDs to the example's new diagram, stereotype, models, shapes and connectors.
2. **Where things go.** New blocks go directly under `/Project/Models`. Associations go in `Models/ModelRelationshipContainer[@Name='relationships']/ModelChildren/ModelRelationshipContainer[@Name='Association']/ModelChildren`. For additions, send only the new children plus the owner chain (owner `Id` and `Name`); send a full child list only when you edit existing children.
3. **Show the «block» label.** A new `SysMLBlock` shows no «block» unless its model has `<Stereotypes><Stereotype Idref="<id>" Name="block"/></Stereotypes>`. Find the id of the project's block stereotype with a search for `BaseType="SysMLBlock"`.
4. **Compartments are set on the shape.** Do not copy `Show*` flags blindly. A template with `ShowOperations="2"` hid the operations; `ShowOperations="1"` showed them. Check the render.
5. **Straight connectors need real bounds.** A horizontal or vertical connector must not have `Width="0"` or `Height="0"`. Make its bounds the union of its points and both multiplicity labels. Otherwise the line is silently not drawn (the labels still are).
6. **Expect new IDs.** The importer replaces the IDs you generate for new elements. In the verification, match new elements by name and owner, not by ID.
7. **Margins.** The PNG export crops close to the shapes (about 3 px). Keep shapes away from the edge if you need white space.

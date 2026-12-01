# UML sequence diagrams in the Windows UI

## Lifelines

- Use the authorized existing diagram or **Diagram → New → Sequence Diagram**. Lay out participants first, then reserve space for long messages, fragment tabs and guards, and notes.
- Select the exact existing actor or classifier in **Model Explorer** and drag it to the canvas. If VP asks **Shape type to create**, choose **Lifeline** for a block. Check the participant's base classifier. Duplicate labels can refer to distinct model elements.
- To display `: Classifier`, select the lifeline header, press **F2**, clear only the instance name, and confirm. At low zoom, a double-click can hit the floating Fit Size control. Use **Stereotypes** in the lifeline context menu if a role is missing.
- For rectangular headers, right-click blank canvas → **Presentation Options → Lifeline Display Options** and turn off **Display Lifelines as Robustness Analysis Icon**. For flat automatic numbering, use **Sequence Number → Single Level** and let VP add the prefixes.
- Use the bottom-center handle to lengthen a lifeline. VP sometimes extended the whole row. Recheck existing messages and note positions after resizing.

## Messages and fragments

1. Select **Message** for a solid call, **Reply Message** for a dashed return, or **Self Message** for a call to the same participant. Drag from sender to receiver at the intended height. For a self-call, leave clearance below the loop.
2. Enter each label once. Inspect autocomplete and confirm the committed text, direction, numbering, and activation placement. VP normally switches back to **Cursor** after drawing.
3. Use **Alt Combined Fragment** for two operands and **Loop Combined Fragment** for one. Draw the rectangle around the intended arrows, enter the initial guard, and verify the bracketed result. To create `opt` or `break`, start with a single-operand loop, then choose **Operator Kind** from the fragment tag's context menu. Changing an existing two-operand fragment did not always remove its second operand. Use **Operand → Remove Operand** for the unwanted row and recheck the resized fragment.
4. For a second guard, open the fragment's **Specification → Interaction Operands**, select the row, and edit **Guard → Constraint**. Add an operand only if one is needed.
5. Moving an existing dashed divider can shift messages. Set the initial divider close to its intended position, then try the **bottom-center resize handle** to extend the lower branch. Check that the divider and every arrow stayed put. Use spaced fragment tops when nesting guards.

## Notes and final checks

Draw a **Note**, enter the text, and click blank canvas to commit. **Escape** can cancel the edit. To change the background, use **Styles and Formatting → Formats → Background**. Leave vertical padding below the last line. One three-line note was visible on the canvas but clipped in the first exported image.

Check exact message labels, return line styles, guard clearance, and sender/receiver activations in the exported PNG. Some native actor views in 17.3 rendered as continuous blue bars. When a dashed lifeline matters, verify the chosen actor-classifier representation with a render. An actor-typed editable lifeline worked in one case and used a labeled rectangular header.

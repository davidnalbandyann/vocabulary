<!-- status: samples -->
# Light, depth, and texture

## Elevation

![A file list with an open menu. Bad: the menu blends into the rows behind it. Good: layered shadows lift the menu above the list.](images/light-depth-texture/elevation.png)

**Look at:** the edge of the menu. On the left its items read as part of the file rows; on the right it sits on its own layer.

**What it is:** How high a surface appears to float above the page, usually shown with shadow.

**When to use it:** Use it for things that overlap other content: menus, popovers, dialogs, and dragged items. Leave content that sits on the page flat.

**Typical value:**

- **Sourced:** Material uses six levels, 0 to 5. Resting elements stay at 0 to 3, and 4 and 5 are kept for states such as hover and dragging ([Material Web, Elevation](https://github.com/material-components/material-web/blob/main/docs/components/elevation.md)).
- **Sourced:** Material's web shadows stack three layers, at 20%, 14%, and 12% opacity ([Material Components Web](https://github.com/material-components/material-components-web/blob/master/packages/mdc-elevation/_elevation-theme.scss)).
- **Rule of thumb:** as a surface rises, make its shadow larger, softer, and farther down.

**Prompt phrase:**

```text
Raise the dropdown above the list with a layered shadow: a 1px hairline ring, a tight 2px contact shadow, and a soft 20px drop at 16% opacity. Keep the list itself flat.
```

<sub>[Example source](examples/light-depth-texture/elevation.html)</sub>

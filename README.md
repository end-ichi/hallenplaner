# Hallenplaner

## Installation

### Linux

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), extract the archive, and open a terminal in the project directory:

```sh
uv sync
uv run main
```

The browser opens automatically. Ctrl+C stops the server.

### Windows / macOS

Consider switching to Linux — it's simply the better choice now.

<sub>
But yeah, the installation is exactly the same pretty much. 
</sub>

## Usage

- Drag equipment from the palette; Shift-click or drag a selection box for multiple items.
- Double-click equipment to edit its label; use the right panel for position, dimensions, rotation and label placement. Font size is adjustable relative to the automatic default (100%); manual enlargement can extend beyond the equipment outline.
- Ctrl+C/X/V, Ctrl+Z/Y, Ctrl+G/Shift+G; R/Shift+R rotates; Delete removes.
- Save a standard with **Als Standard speichern**. State lives in the gitignored `.work/` directory. **Werkseinstellung** restores the bundled layout; deleting `.work/` resets persisted state.
- Export PNG or save/open editable JSON plans.

Coordinates are metres, measured from the top left to the object centre. Equipment sizes and the factory layout are adjustable estimates, not a safety-certified setup. Foam block faces A/H/F assume a 1 × 1.2 × 1.6 m block; Bock assumes 1.1 × 0.55 m. Positive text rotation is counterclockwise.

## Example
![example](./default.png)


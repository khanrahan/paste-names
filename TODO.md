# TODO

## Menu check

- `scope_selection_media_panel` uses `all()`, which is true for an empty selection, so
  the menu item may appear with nothing selected, and would print `Renamed 0 items.` In
  `set-in-out-marks`, right-clicking empty space in the Media Panel did this. Test it
  here in Flame. If it happens, change the check to `bool(selection) and all(...)`.

## Clipboard whitespace

- Decide whether to strip spaces and tabs from each name. `get_clipboard_lines` only
  uses `strip()` to leave out empty lines, so text copied with a stray trailing space
  or tab gives a clip called `Shot_010 `. Stripping would change what gets pasted.

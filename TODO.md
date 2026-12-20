# TODO

## Clipboard whitespace

- Decide whether to strip spaces and tabs from each name. `get_clipboard_lines` only
  uses `strip()` to leave out empty lines, so text copied with a stray trailing space
  or tab gives a clip called `Shot_010 `. Stripping would change what gets pasted.

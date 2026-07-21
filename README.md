# Paste Names

Plugin for [Autodesk Flame software](http://www.autodesk.com/products/flame).

Name selected clips using names pasted from the clipboard, one name per line.
Empty lines on the clipboard are ignored.  The number of selected items must be
equal to or less than the number of non-empty lines on the clipboard.

## Example
Useful for renaming multiple clips in the Media Panel or on the Desktop.   

1. Copy new names to the clipboard (for example, from a spreadsheet)
2. Select the clips you want to rename 
3. Right-click and select `Paste...` `>` `Paste Names`

All of the selected clips will be renamed to the names on the clipboard, in order.
Hopefully, saving more than a few clicks and keystrokes.

## Compatibility
|Release Version|Flame Version|
|---|---|
|v1.X.X|Flame 2025 and up|

## Installation

### Flame 2025 and newer
To make available to all users on the workstation, copy `paste_names.py` to `/opt/Autodesk/shared/python/`

For specific users, copy `paste_names.py` to the appropriate path below...
|Platform|Path|
|---|---|
|Linux|`/home/<user_name>/flame/python/`|
|Mac|`/Users/<user_name>/Library/Preferences/Autodesk/flame/python/`|

### Last Step
Finally, inside of Flame, go to Flame (fish) menu `>` Python `>` Rescan Python Hooks

## Menus
- Right-click selected items on the Desktop `>` Paste... `>` Paste Names
- Right-click selected items in the Media Panel `>` Paste... `>` Paste Names

## Acknowledgements
Many thanks to [pyflame.com](http://www.pyflame.com)

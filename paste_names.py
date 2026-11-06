"""
Script Name: Paste Names
Written by: Kieran Hanrahan

Script Version: 1.0.0
Flame Version: 2025

URL: http://github.com/khanrahan/paste-names

Creation Date: 07.20.26
Update Date: 07.20.26

Description:

    Name selected clips using names pasted from the clipboard, one name per
    line.  Empty lines on the clipboard are ignored.  The number of selected
    items must be equal to or less than the number of non-empty lines on the
    clipboard.

Menus:

    Right-click selected items on the Desktop > Paste... >
        Paste Names
    Right-click selected items in the Media Panel > Paste... >
        Paste Names

To Install:

    For all users, copy this file to:
    /opt/Autodesk/shared/python/

    For a specific user on Linux, copy this file to:
    /home/<user_name>/flame/python/

    For a specific user on Mac, copy this file to:
    /Users/<user_name>/Library/Preferences/Autodesk/flame/python/
"""  # noqa: D205, D212, D415

from __future__ import annotations

from collections.abc import Sized
from typing import Any

import flame
from PySide6 import QtWidgets

TITLE = 'Paste Names'
VERSION_INFO = (1, 0, 0)
VERSION = '.'.join(str(num) for num in VERSION_INFO)
TITLE_VERSION = f'{TITLE} v{VERSION}'
MESSAGE_PREFIX = '[PYTHON]'


def message(string: str) -> None:
    """Print message to shell window, prefixed with MESSAGE_PREFIX.

    Args:
        string: Message string to print.
    """
    print(MESSAGE_PREFIX, string)


def get_clipboard_lines() -> list[str]:
    """Get non-empty clipboard lines.

    Returns:
        The lines on the clipboard, leaving out any that are empty.
    """
    clipboard = QtWidgets.QApplication.clipboard().text()
    return [line for line in clipboard.splitlines() if line.strip()]


def plural_s(item: Sized) -> str:
    """Return an 's' if item length is not 1.

    Used to add a trailing s to a name in an fstring if it should be plural.
    Zero or multiple will return a trailing s.

    Args:
        item: Anything with a length.

    Returns:
        An empty string if item has a length of 1, otherwise 's'.
    """
    return '' if len(item) == 1 else 's'


def paste_names(selection: tuple[object, ...]) -> None:
    """Name selected items using non-empty clipboard lines.

    Any lines beyond the number of selected items are ignored.

    Args:
        selection: Tuple of the selected Flame objects.
    """
    message(TITLE_VERSION)
    message(f'Script called from {__file__}')

    lines = get_clipboard_lines()
    if len(lines) < len(selection):
        error_message = (
            f'{len(selection)} item{plural_s(selection)} selected and the '
            f'clipboard contains {len(lines)} line{plural_s(lines)}.  '
            'Not enough lines on the clipboard to rename all selected items.'
        )
        flame.messages.show_in_dialog(
                title=TITLE,
                message=error_message,
                type='error',
                buttons=['Ok'],
        )
        message('Too few lines on the clipboard.')
        message('Cancelled!')
        return

    for item, line in zip(selection, lines, strict=False):
        item.name = line

    message(f'Renamed {len(selection)} item{plural_s(selection)}.')
    message('Done!')


def scope_selection_media_panel(selection: tuple[object, ...]) -> bool:
    """Determine if selection is only PyClip or PySequence objects.

    Args:
        selection: Tuple of selected Flame objects to validate.

    Returns:
        True if all items are PyClip or PySequence objects.
    """
    valid_objects = (
        flame.PyClip,
        flame.PySequence,
    )

    return all(isinstance(item, valid_objects) for item in selection)


def get_media_panel_custom_ui_actions() -> list[dict[str, Any]]:
    """Add menu items to Media Panel or Desktop Reels right click menu."""
    menu_name = 'Paste...'
    action = {
        'name': TITLE,
        'isVisible': scope_selection_media_panel,
        'execute': paste_names,
        'minimumVersion': '2025.0.0.0'
    }
    menu = {'name': menu_name, 'actions': [action]}
    return [menu]

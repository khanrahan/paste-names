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
"""

import flame
from PySide6 import QtWidgets

TITLE = 'Paste Names'
VERSION_INFO = (1, 0, 0)
VERSION = '.'.join(str(num) for num in VERSION_INFO)
TITLE_VERSION = f'{TITLE} v{VERSION}'
MESSAGE_PREFIX = '[PYTHON]'

MEDIA_PANEL_OBJECTS = (
        flame.PyClip,
        flame.PySequence,
)


def message(string):
    """Print message to shell window and append global MESSAGE_PREFIX."""
    print(' '.join([MESSAGE_PREFIX, string]))


def get_clipboard_contents():
    """Get non-empty clipboard lines.

    Returns an empty list if no Qt application instance is available.
    """
    qt_app_instance = QtWidgets.QApplication.instance()
    if qt_app_instance is None:
        return []
    clipboard = qt_app_instance.clipboard().text()
    return [line for line in clipboard.splitlines() if line.strip()]


def plural_s(item):
    """Examine an item's length and return an 's' if necessary.

    Used to add a trailing s to a name in an fstring if it should be plural.
    Zero or multiple will return a trailing s.

    https://stackoverflow.com/questions/21872366/plural-string-formatting
    """
    return f'{"s"[:len(item) ^ 1]}'


def paste_names(selection):
    """Name selected items using non-empty clipboard lines."""
    message(TITLE_VERSION)
    message(f'Script called from {__file__}')

    clipboard_contents = get_clipboard_contents()
    if len(clipboard_contents) < len(selection):
        error_message = (
            f'{len(selection)} item{plural_s(selection)} selected and the '
            f'clipboard contains {len(clipboard_contents)} '
            f'line{plural_s(clipboard_contents)}.  '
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

    for obj, new_name in zip(selection, clipboard_contents):
        obj.name = new_name

    message(f'Renamed {len(selection)} item{plural_s(selection)}.')
    message('Done!')


def scope_selection(selection, objects):
    """Test if the selection only contains the specified objects."""
    return all(isinstance(item, objects) for item in selection)


def scope_media_panel_objects(selection):
    """Filter for media panel objects."""
    return scope_selection(selection, MEDIA_PANEL_OBJECTS)


def get_media_panel_custom_ui_actions():
    """Add menu items to Media Panel or Desktop Reels right click menu."""
    menu_name = 'Paste...'
    action = {
        'name': TITLE,
        'isVisible': scope_media_panel_objects,
        'execute': paste_names,
        'minimumVersion': '2025.0.0.0'
    }
    menu = {'name': menu_name, 'actions': [action]}
    return [menu]

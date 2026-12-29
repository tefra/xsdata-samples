from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:schemas-microsoft-com:office:excel"


class StObjectType(StrEnum):
    BUTTON = "Button"
    CHECKBOX = "Checkbox"
    DIALOG = "Dialog"
    DROP = "Drop"
    EDIT = "Edit"
    GBOX = "GBox"
    LABEL = "Label"
    LINE_A = "LineA"
    LIST = "List"
    MOVIE = "Movie"
    NOTE = "Note"
    PICT = "Pict"
    RADIO = "Radio"
    RECT_A = "RectA"
    SCROLL = "Scroll"
    SPIN = "Spin"
    SHAPE = "Shape"
    GROUP = "Group"
    RECT = "Rect"

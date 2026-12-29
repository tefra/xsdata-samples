from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


class StOleObjectFollowColorScheme(StrEnum):
    NONE = "none"
    FULL = "full"
    TEXT_AND_BACKGROUND = "textAndBackground"

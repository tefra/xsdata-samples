from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


class StSplitterBarState(StrEnum):
    MINIMIZED = "minimized"
    RESTORED = "restored"
    MAXIMIZED = "maximized"

from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StPresetLineDashVal(StrEnum):
    SOLID = "solid"
    DOT = "dot"
    DASH = "dash"
    LG_DASH = "lgDash"
    DASH_DOT = "dashDot"
    LG_DASH_DOT = "lgDashDot"
    LG_DASH_DOT_DOT = "lgDashDotDot"
    SYS_DASH = "sysDash"
    SYS_DOT = "sysDot"
    SYS_DASH_DOT = "sysDashDot"
    SYS_DASH_DOT_DOT = "sysDashDotDot"

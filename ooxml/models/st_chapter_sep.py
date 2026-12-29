from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StChapterSep(StrEnum):
    HYPHEN = "hyphen"
    PERIOD = "period"
    COLON = "colon"
    EM_DASH = "emDash"
    EN_DASH = "enDash"

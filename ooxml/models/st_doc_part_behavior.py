from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StDocPartBehavior(StrEnum):
    CONTENT = "content"
    P = "p"
    PG = "pg"

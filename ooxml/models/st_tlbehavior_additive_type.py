from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


class StTlbehaviorAdditiveType(StrEnum):
    BASE = "base"
    SUM = "sum"
    REPL = "repl"
    MULT = "mult"
    NONE = "none"

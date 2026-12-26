from __future__ import annotations

from enum import StrEnum


class WedgeType(StrEnum):
    CRESCENDO = "crescendo"
    DIMINUENDO = "diminuendo"
    STOP = "stop"
    CONTINUE = "continue"

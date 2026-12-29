from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


class StRtype(StrEnum):
    ARC = "arc"
    CALLOUT = "callout"
    CONNECTOR = "connector"
    ALIGN = "align"

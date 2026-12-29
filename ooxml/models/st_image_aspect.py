from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


class StImageAspect(StrEnum):
    IGNORE = "ignore"
    AT_MOST = "atMost"
    AT_LEAST = "atLeast"

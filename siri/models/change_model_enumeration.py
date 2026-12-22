from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class ChangeModelEnumeration(StrEnum):
    MINIMAL = "minimal"
    LINEAR = "linear"
    STATISTIC = "statistic"

from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class SensitivityEnumeration(StrEnum):
    """
    Values for Sensitivity.
    """

    VERY_HIGH = "veryHigh"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    VERY_LOW = "veryLow"

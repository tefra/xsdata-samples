from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


class ProbabilityOfOccurrenceEnum1(StrEnum):
    CERTAIN = "certain"
    PROBABLE = "probable"
    RISK_OF = "riskOf"
    EXTENDED = "_extended"

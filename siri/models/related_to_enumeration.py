from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class RelatedToEnumeration(StrEnum):
    """
    Values for Type of Source.
    """

    CAUSE = "cause"
    EFFECT = "effect"
    CORRECTION_TO = "correctionTo"
    UPDATE = "update"
    SUPERCEDES = "supercedes"
    SUPERCEDED_BY = "supercededBy"
    ASSOCIATED = "associated"

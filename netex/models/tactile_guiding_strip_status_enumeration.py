from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class TactileGuidingStripStatusEnumeration(StrEnum):
    GOOD_AND_CONTRASTED = "goodAndContrasted"
    PRIMITIVE = "primitive"
    INCORRECT = "incorrect"
    BAD = "bad"

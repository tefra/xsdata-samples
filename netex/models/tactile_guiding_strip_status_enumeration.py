from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class TactileGuidingStripStatusEnumeration(StrEnum):
    """
    Allowed values for the status of the Tactile Guiding Strip.

    Attributes:
        GOOD_AND_CONTRASTED: When the guiding strip has the expected
            quality level.
        PRIMITIVE: When there is no guiding strip as such but a
            decorative element or ledge can be used for this purpose.
        INCORRECT: When there is a guiding strip but it does not
            correspond to a path that can actually be used (passes
            through the middle of an obstacle without going around it
            for example).
        BAD: When the guiding strip is degraded and difficult to
            interpret.
    """

    GOOD_AND_CONTRASTED = "goodAndContrasted"
    PRIMITIVE = "primitive"
    INCORRECT = "incorrect"
    BAD = "bad"

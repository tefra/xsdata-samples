from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class BollardCrossingEnumeration(StrEnum):
    """
    Allowed values for the bollards on crossings.

    Attributes:
        NONE:
        CONTRASTED: Bollards on both sides and well contrasted with the
            environment.
        YES: Bollards on either side of the crossing (with no
            information about the contrast).
        PARTIAL: Bollards only on one side of the crossing.
        LIMITED: Bollards present but too low or poorly positioned in
            relation to the crossing.
    """

    NONE = "none"
    CONTRASTED = "contrasted"
    YES = "yes"
    PARTIAL = "partial"
    LIMITED = "limited"

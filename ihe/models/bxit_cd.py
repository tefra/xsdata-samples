from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.cd import Cd

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class BxitCd(Cd):
    """
    Parameters
    ----------
    qty
        The quantity in which the bag item occurs in its containing bag.
    """

    class Meta:
        name = "BXIT_CD"

    qty: int = field(
        default=1,
        metadata={
            "type": "Attribute",
        },
    )

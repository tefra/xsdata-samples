from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.ivl_pq import IvlPq

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class BxitIvlPq(IvlPq):
    """
    Parameters
    ----------
    qty
        The quantity in which the bag item occurs in its containing bag.
    """

    class Meta:
        name = "BXIT_IVL_PQ"

    qty: int = field(
        default=1,
        metadata={
            "type": "Attribute",
        },
    )

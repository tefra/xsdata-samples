from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.ivl_ts import IvlTs
from ihe.models.pq import Pq

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class HxitPq(Pq):
    """
    Parameters
    ----------
    valid_time
        The time interval during which the given information was, is, or is
        expected to be valid. The interval can be open or closed, as well as
        infinite or undefined on either side.
    """

    class Meta:
        name = "HXIT_PQ"

    valid_time: IvlTs | None = field(
        default=None,
        metadata={
            "name": "validTime",
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        },
    )

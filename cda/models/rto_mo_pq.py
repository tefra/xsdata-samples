from __future__ import annotations

from dataclasses import dataclass, field

from cda.models.mo import Mo
from cda.models.pq import Pq
from cda.models.qty import Qty

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class RtoMoPq(Qty):
    """
    :ivar numerator: The quantity that is being divided in the ratio.
        The default is the integer number 1 (one).
    :ivar denominator: The quantity that devides the numerator in the
        ratio. The default is the integer number 1 (one). The
        denominator must not be zero.
    """

    class Meta:
        name = "RTO_MO_PQ"

    numerator: Mo = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    denominator: Pq = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )

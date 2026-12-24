from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.any import AnyType
from ihe.models.pq import Pq
from ihe.models.ts import Ts

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class SlistTs(AnyType):
    """
    Parameters
    ----------
    origin
        The origin of the list item value scale, i.e., the physical quantity
        that a zero-digit in the sequence would represent.
    scale
        A ratio-scale quantity that is factored out of the digit sequence.
    digits
        A sequence of raw digits for the sample values. This is typically
        the raw output of an A/D converter.
    """

    class Meta:
        name = "SLIST_TS"

    origin: Ts = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    scale: Pq = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    digits: list[int] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
            "tokens": True,
            "required": True,
        },
    )

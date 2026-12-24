from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.any import AnyType
from ihe.models.pq import Pq
from ihe.models.ts import Ts

__NAMESPACE__ = "urn:hl7-org:v3"


@dataclass(kw_only=True)
class GlistTs(AnyType):
    """
    Parameters
    ----------
    head
        This is the start-value of the generated list.
    increment
        The difference between one value and its previous different value.
        For example, to generate the sequence (1; 4; 7; 10; 13; ...) the
        increment is 3; likewise to generate the sequence (1; 1; 4; 4; 7; 7;
        10; 10; 13; 13; ...) the increment is also 3.
    period
        If non-NULL, specifies that the sequence alternates, i.e., after
        this many increments, the sequence item values roll over to start
        from the initial sequence item value. For example, the sequence (1;
        2; 3; 1; 2; 3; 1; 2; 3; ...) has period 3; also the sequence (1; 1;
        2; 2; 3; 3; 1; 1; 2; 2; 3; 3; ...) has period 3 too.
    denominator
        The integer by which the index for the sequence is divided,
        effectively the number of times the sequence generates the same
        sequence item value before incrementing to the next sequence item
        value. For example, to generate the sequence (1; 1; 1; 2; 2; 2; 3;
        3; 3; ...)  the denominator is 3.
    """

    class Meta:
        name = "GLIST_TS"

    head: Ts = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    increment: Pq = field(
        metadata={
            "type": "Element",
            "namespace": "urn:hl7-org:v3",
        }
    )
    period: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    denominator: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )

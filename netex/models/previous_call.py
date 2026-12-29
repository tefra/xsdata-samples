from __future__ import annotations

from dataclasses import dataclass, field

from .previous_call_versioned_child_structure import (
    PreviousCallVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PreviousCall(PreviousCallVersionedChildStructure):
    """
    An already completed CALL of a VEHICLE JOURNEY that occurred earlier in
    the the JOURNEY PATTERN before the current stop.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )

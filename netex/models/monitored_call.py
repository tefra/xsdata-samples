from __future__ import annotations

from dataclasses import dataclass, field

from .monitored_call_versioned_child_structure import (
    MonitoredCallVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MonitoredCall(MonitoredCallVersionedChildStructure):
    """
    Current monitored real-time CALL.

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

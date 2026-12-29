from __future__ import annotations

from dataclasses import dataclass, field

from .access_equipment_version_structure import AccessEquipmentVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class QueueingEquipmentVersionStructure(AccessEquipmentVersionStructure):
    """
    Type for a QUEUEING EQUIPMENT.

    Attributes:
        number_of_servers: Number of queue server points.
        railed_queue: Whether queueing are is controlled by cattle bars.
        ticketed_queue: Whether queue is controlled by numbered tickets.
        disabled_priority: Whether there is priority access for disabled
            (no-queue).+v1.1
        queuing_seated_possible: Whether queuing may be done
            seated.+v1.1
    """

    class Meta:
        name = "QueueingEquipment_VersionStructure"

    number_of_servers: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfServers",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    railed_queue: bool | None = field(
        default=None,
        metadata={
            "name": "RailedQueue",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    ticketed_queue: bool | None = field(
        default=None,
        metadata={
            "name": "TicketedQueue",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    disabled_priority: bool | None = field(
        default=None,
        metadata={
            "name": "DisabledPriority",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    queuing_seated_possible: bool | None = field(
        default=None,
        metadata={
            "name": "QueuingSeatedPossible",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

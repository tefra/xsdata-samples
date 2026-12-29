from __future__ import annotations

from dataclasses import dataclass, field

from .link_version_structure import LinkVersionStructure
from .operational_context_ref import OperationalContextRef
from .scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from .vehicle_mode import VehicleMode

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceLinkVersionStructure(LinkVersionStructure):
    """
    Type for SERVICE LINK.

    Attributes:
        from_point_ref: Identifier of SCHEDULED STOP POINT from which
            Link starts.
        to_point_ref: Identifier of SCHEDULED STOP POINT at which Link
            ends.
        vehicle_mode:
        operational_context_ref:
    """

    class Meta:
        name = "ServiceLink_VersionStructure"

    from_point_ref: ScheduledStopPointRefStructure = field(
        metadata={
            "name": "FromPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    to_point_ref: ScheduledStopPointRefStructure = field(
        metadata={
            "name": "ToPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    vehicle_mode: VehicleMode | None = field(
        default=None,
        metadata={
            "name": "VehicleMode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    operational_context_ref: OperationalContextRef | None = field(
        default=None,
        metadata={
            "name": "OperationalContextRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

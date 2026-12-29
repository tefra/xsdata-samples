from __future__ import annotations

from dataclasses import dataclass, field

from .link_version_structure import LinkVersionStructure
from .operational_context_ref import OperationalContextRef
from .timing_point_ref_structure import TimingPointRefStructure
from .vehicle_mode import VehicleMode

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimingLinkVersionStructure(LinkVersionStructure):
    """
    Type for TIMING LINK.

    Attributes:
        from_point_ref: Identifier of TIMING POINT from which LINK
            starts.
        to_point_ref: Identifier of TIMING POINT at which LINK ends.
        vehicle_mode:
        operational_context_ref:
    """

    class Meta:
        name = "TimingLink_VersionStructure"

    from_point_ref: TimingPointRefStructure = field(
        metadata={
            "name": "FromPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    to_point_ref: TimingPointRefStructure = field(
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

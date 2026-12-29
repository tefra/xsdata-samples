from __future__ import annotations

from dataclasses import dataclass, field

from .blocks_in_frame_rel_structure import BlocksInFrameRelStructure
from .common_version_frame_structure import CommonVersionFrameStructure
from .courses_of_journeys_in_frame_rel_structure import (
    CoursesOfJourneysInFrameRelStructure,
)
from .recharging_plans_rel_structure import RechargingPlansRelStructure
from .relief_opportunities_in_frame_rel_structure import (
    ReliefOpportunitiesInFrameRelStructure,
)
from .service_calendar_frame_ref import ServiceCalendarFrameRef
from .vehicle_services_in_frame_rel_structure import (
    VehicleServicesInFrameRelStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleScheduleVersionFrameStructure(CommonVersionFrameStructure):
    """
    Type for a VEHICLE SCHEDULE FRAME.

    Attributes:
        service_calendar_frame_ref:
        blocks: BLOCKs in frame.
        courses_of_journeys: COURSE OF JOURNEYs (Runs) in frame.
        vehicle_services: VEHICLE SERVICES in frame.
        relief_opportunities: VEHICLE SERVICES in frame.
        recharging_plans: List of RECHARGING PLANs in frame.
    """

    class Meta:
        name = "VehicleSchedule_VersionFrameStructure"

    service_calendar_frame_ref: ServiceCalendarFrameRef | None = field(
        default=None,
        metadata={
            "name": "ServiceCalendarFrameRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    blocks: BlocksInFrameRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    courses_of_journeys: CoursesOfJourneysInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "coursesOfJourneys",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_services: VehicleServicesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "vehicleServices",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    relief_opportunities: ReliefOpportunitiesInFrameRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "reliefOpportunities",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    recharging_plans: RechargingPlansRelStructure | None = field(
        default=None,
        metadata={
            "name": "rechargingPlans",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

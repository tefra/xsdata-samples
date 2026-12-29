from __future__ import annotations

from dataclasses import dataclass, field

from .common_version_frame_structure import CommonVersionFrameStructure
from .fleets_rel_structure import FleetsRelStructure
from .mobility_service_constraint_zones_in_frame_rel_structure import (
    MobilityServiceConstraintZonesInFrameRelStructure,
)
from .mobility_services_rel_structure import MobilityServicesRelStructure
from .modes_of_operation_rel_structure import ModesOfOperationRelStructure
from .online_services_rel_structure import OnlineServicesRelStructure
from .pool_of_vehicles_rel_structure import PoolOfVehiclesRelStructure
from .vehicle_meeting_links_in_frame_rel_structure import (
    VehicleMeetingLinksInFrameRelStructure,
)
from .vehicle_meeting_places_rel_structure import (
    VehicleMeetingPlacesRelStructure,
)
from .vehicle_meeting_point_assignments_in_frame_rel_structure import (
    VehicleMeetingPointAssignmentsInFrameRelStructure,
)
from .vehicle_meeting_points_in_frame_rel_structure import (
    VehicleMeetingPointsInFrameRelStructure,
)
from .vehicle_service_place_assignments_rel_structure import (
    VehicleServicePlaceAssignmentsRelStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MobilityServiceVersionFrameStructure(CommonVersionFrameStructure):
    """
    Type for a MOBILITY SERVICE FRAME.

    Attributes:
        fleets: FLEETs in Frame
        pools_of_vehicles: POOLs OF VEHICLEs in Frame
        modes_of_operation: MODEs of OPERATION
        mobility_services: MOBILITY SERVICEs in frame.
        online_services: ONLINE SERVICEs in frame.
        vehicle_meeting_points: VEHICLE MEETING POINTs in frame.
        vehicle_meeting_links: VEHICLE MEETING POINTs in frame.
        vehicle_meeting_point_assignments: VEHICLE MEETING POINT
            ASSIGNMENTs in frame.
        vehicle_meeting_places: VEHICLE MEETING PLACES in frame.
        vehicle_meeting_place_assignments: VEHICLE SERVICE PLACE
            ASSIGNMENTs in frame.
        mobility_service_constraint_zones: Zone use restrictions in
            FRAME.
    """

    class Meta:
        name = "MobilityService_VersionFrameStructure"

    fleets: FleetsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    pools_of_vehicles: PoolOfVehiclesRelStructure | None = field(
        default=None,
        metadata={
            "name": "poolsOfVehicles",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    modes_of_operation: ModesOfOperationRelStructure | None = field(
        default=None,
        metadata={
            "name": "modesOfOperation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    mobility_services: MobilityServicesRelStructure | None = field(
        default=None,
        metadata={
            "name": "mobilityServices",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    online_services: OnlineServicesRelStructure | None = field(
        default=None,
        metadata={
            "name": "onlineServices",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_meeting_points: VehicleMeetingPointsInFrameRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "vehicleMeetingPoints",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    vehicle_meeting_links: VehicleMeetingLinksInFrameRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "vehicleMeetingLinks",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    vehicle_meeting_point_assignments: (
        VehicleMeetingPointAssignmentsInFrameRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "vehicleMeetingPointAssignments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_meeting_places: VehicleMeetingPlacesRelStructure | None = field(
        default=None,
        metadata={
            "name": "vehicleMeetingPlaces",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_meeting_place_assignments: (
        VehicleServicePlaceAssignmentsRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "vehicleMeetingPlaceAssignments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    mobility_service_constraint_zones: (
        MobilityServiceConstraintZonesInFrameRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "mobilityServiceConstraintZones",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

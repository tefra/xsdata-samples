from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.abnormal_traffic import AbnormalTraffic
from datexii.models.capacity_management_measure import (
    CapacityManagementMeasure,
)
from datexii.models.delays import Delays
from datexii.models.extension_type import ExtensionType
from datexii.models.itinerary import Itinerary
from datexii.models.multilingual_string import MultilingualString
from datexii.models.pt_schedule import PtSchedule
from datexii.models.route_allocation import RouteAllocation
from datexii.models.specific_destination_facility import (
    SpecificDestinationFacility,
)
from datexii.models.supplementary_positional_description import (
    SupplementaryPositionalDescription,
)
from datexii.models.traffic_constriction_type_enum_2 import (
    TrafficConstrictionTypeEnum2,
)
from datexii.models.traffic_regulation_order_versioned_reference_2 import (
    TrafficRegulationOrderVersionedReference2,
)
from datexii.models.traffic_status_value import TrafficStatusValue
from datexii.models.travel_time_data import TravelTimeData

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class RouteDescription:
    name_of_route: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "nameOfRoute",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    route_closed: bool | None = field(
        default=None,
        metadata={
            "name": "routeClosed",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    is_public_transport_route: bool | None = field(
        default=None,
        metadata={
            "name": "isPublicTransportRoute",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    tro_reference: list[TrafficRegulationOrderVersionedReference2] = field(
        default_factory=list,
        metadata={
            "name": "troReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    priority_index: int | None = field(
        default=None,
        metadata={
            "name": "priorityIndex",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
            "min_inclusive": 0,
            "max_inclusive": 10,
        },
    )
    capacity_available: bool | None = field(
        default=None,
        metadata={
            "name": "capacityAvailable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    signed_rerouting: bool | None = field(
        default=None,
        metadata={
            "name": "signedRerouting",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    entry: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
            "max_length": 1024,
        },
    )
    exit: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
            "max_length": 1024,
        },
    )
    road_or_junction_number: str | None = field(
        default=None,
        metadata={
            "name": "roadOrJunctionNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
            "max_length": 1024,
        },
    )
    traffic_constriction: TrafficConstrictionTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "trafficConstriction",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    route_length: int | None = field(
        default=None,
        metadata={
            "name": "routeLength",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    itinerary: Itinerary | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    route_allocation: list[RouteAllocation] = field(
        default_factory=list,
        metadata={
            "name": "routeAllocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    specific_destination_facility: SpecificDestinationFacility | None = field(
        default=None,
        metadata={
            "name": "specificDestinationFacility",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    pt_route_schedule: list[PtSchedule] = field(
        default_factory=list,
        metadata={
            "name": "ptRouteSchedule",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    capacity_management_measure: list[CapacityManagementMeasure] = field(
        default_factory=list,
        metadata={
            "name": "capacityManagementMeasure",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    supplementary_positional_description: (
        SupplementaryPositionalDescription | None
    ) = field(
        default=None,
        metadata={
            "name": "supplementaryPositionalDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    abnormal_traffic: AbnormalTraffic | None = field(
        default=None,
        metadata={
            "name": "abnormalTraffic",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    route_delays: Delays | None = field(
        default=None,
        metadata={
            "name": "routeDelays",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    traffic_status: TrafficStatusValue | None = field(
        default=None,
        metadata={
            "name": "trafficStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    travel_time_data: list[TravelTimeData] = field(
        default_factory=list,
        metadata={
            "name": "travelTimeData",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )
    route_description_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_routeDescriptionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/reroutingManagementEnhanced",
        },
    )

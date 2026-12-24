from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.airport_heliport_availability import (
    AirportHeliportAvailability,
)
from aixm.models.airport_heliport_responsibility_organisation import (
    AirportHeliportResponsibilityOrganisation,
)
from aixm.models.airspace_activation import AirspaceActivation
from aixm.models.airspace_layer_class import AirspaceLayerClass
from aixm.models.altimeter_source_status import AltimeterSourceStatus
from aixm.models.apron_area_availability import ApronAreaAvailability
from aixm.models.circling_restriction import CirclingRestriction
from aixm.models.condition_combination_type import ConditionCombination
from aixm.models.flight_condition_combination_type import (
    FlightConditionCombination,
)
from aixm.models.ground_lighting_availability import GroundLightingAvailability
from aixm.models.light_element_status import LightElementStatus
from aixm.models.manoeuvring_area_availability import (
    ManoeuvringAreaAvailability,
)
from aixm.models.navaid_equipment_monitoring import NavaidEquipmentMonitoring
from aixm.models.navaid_operational_status import NavaidOperationalStatus
from aixm.models.online_contact import OnlineContact
from aixm.models.postal_address import PostalAddress
from aixm.models.procedure_availability import ProcedureAvailability
from aixm.models.radio_communication_operational_status import (
    RadioCommunicationOperationalStatus,
)
from aixm.models.route_availability import RouteAvailability
from aixm.models.runway_declared_distance_value import (
    RunwayDeclaredDistanceValue,
)
from aixm.models.service_operational_status import ServiceOperationalStatus
from aixm.models.special_navigation_station_status import (
    SpecialNavigationStationStatus,
)
from aixm.models.telephone_contact import TelephoneContact
from aixm.models.unit_availability import UnitAvailability
from aixm.models.vertical_structure_lighting_status import (
    VerticalStructureLightingStatus,
)
from aixm.models.vertical_structure_part import VerticalStructurePart
from aixm.models.workarea_activity import WorkareaActivity

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class PropertiesWithSchedulePropertyType(AbstractAixmpropertyType):
    choice: (
        LightElementStatus
        | TelephoneContact
        | PostalAddress
        | OnlineContact
        | ServiceOperationalStatus
        | RadioCommunicationOperationalStatus
        | FlightConditionCombination
        | RouteAvailability
        | ProcedureAvailability
        | CirclingRestriction
        | UnitAvailability
        | VerticalStructurePart
        | VerticalStructureLightingStatus
        | SpecialNavigationStationStatus
        | NavaidOperationalStatus
        | NavaidEquipmentMonitoring
        | AirspaceLayerClass
        | AirspaceActivation
        | RunwayDeclaredDistanceValue
        | ManoeuvringAreaAvailability
        | GroundLightingAvailability
        | ApronAreaAvailability
        | WorkareaActivity
        | ConditionCombination
        | AltimeterSourceStatus
        | AirportHeliportResponsibilityOrganisation
        | AirportHeliportAvailability
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "LightElementStatus",
                    "type": LightElementStatus,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "TelephoneContact",
                    "type": TelephoneContact,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "PostalAddress",
                    "type": PostalAddress,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "OnlineContact",
                    "type": OnlineContact,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ServiceOperationalStatus",
                    "type": ServiceOperationalStatus,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RadioCommunicationOperationalStatus",
                    "type": RadioCommunicationOperationalStatus,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "FlightConditionCombination",
                    "type": FlightConditionCombination,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RouteAvailability",
                    "type": RouteAvailability,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ProcedureAvailability",
                    "type": ProcedureAvailability,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "CirclingRestriction",
                    "type": CirclingRestriction,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "UnitAvailability",
                    "type": UnitAvailability,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "VerticalStructurePart",
                    "type": VerticalStructurePart,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "VerticalStructureLightingStatus",
                    "type": VerticalStructureLightingStatus,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "SpecialNavigationStationStatus",
                    "type": SpecialNavigationStationStatus,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NavaidOperationalStatus",
                    "type": NavaidOperationalStatus,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "NavaidEquipmentMonitoring",
                    "type": NavaidEquipmentMonitoring,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirspaceLayerClass",
                    "type": AirspaceLayerClass,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirspaceActivation",
                    "type": AirspaceActivation,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "RunwayDeclaredDistanceValue",
                    "type": RunwayDeclaredDistanceValue,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ManoeuvringAreaAvailability",
                    "type": ManoeuvringAreaAvailability,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "GroundLightingAvailability",
                    "type": GroundLightingAvailability,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ApronAreaAvailability",
                    "type": ApronAreaAvailability,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "WorkareaActivity",
                    "type": WorkareaActivity,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "ConditionCombination",
                    "type": ConditionCombination,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AltimeterSourceStatus",
                    "type": AltimeterSourceStatus,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportHeliportResponsibilityOrganisation",
                    "type": AirportHeliportResponsibilityOrganisation,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
                {
                    "name": "AirportHeliportAvailability",
                    "type": AirportHeliportAvailability,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                },
            ),
        },
    )

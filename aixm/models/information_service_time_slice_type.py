from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.aerial_refuelling_property_type import (
    AerialRefuellingPropertyType,
)
from aixm.models.airport_heliport_property_type import (
    AirportHeliportPropertyType,
)
from aixm.models.airspace_property_type import AirspacePropertyType
from aixm.models.callsign_detail_property_type import (
    CallsignDetailPropertyType,
)
from aixm.models.code_facility_ranking_type import CodeFacilityRankingType
from aixm.models.code_flight_destination_type import CodeFlightDestinationType
from aixm.models.code_service_information_type import (
    CodeServiceInformationType,
)
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.contact_information_property_type import (
    ContactInformationPropertyType,
)
from aixm.models.elevated_point_property_type import ElevatedPointPropertyType
from aixm.models.holding_pattern_property_type import (
    HoldingPatternPropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.procedure_property_type_2 import ProcedurePropertyType2
from aixm.models.radio_communication_channel_property_type import (
    RadioCommunicationChannelPropertyType,
)
from aixm.models.route_portion_property_type import RoutePortionPropertyType
from aixm.models.service_operational_status_property_type import (
    ServiceOperationalStatusPropertyType,
)
from aixm.models.text_name_type import TextNameType
from aixm.models.unit_property_type import UnitPropertyType
from aixm.models.vorproperty_type import VorpropertyType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class InformationServiceTimeSliceType(AbstractAixmtimeSliceType):
    flight_operations: CodeFlightDestinationType | None = field(
        default=None,
        metadata={
            "name": "flightOperations",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    rank: CodeFacilityRankingType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    compliant_icao: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "compliantICAO",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    name: TextNameType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    location: ElevatedPointPropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    service_provider: UnitPropertyType | None = field(
        default=None,
        metadata={
            "name": "serviceProvider",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    call_sign: list[CallsignDetailPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "call-sign",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    radio_communication: list[RadioCommunicationChannelPropertyType | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "radioCommunication",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
    )
    ground_communication: list[ContactInformationPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "groundCommunication",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    availability: list[ServiceOperationalStatusPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    annotation: list[NotePropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    type_value: CodeServiceInformationType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    voice: CodeYesNoType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    data_link: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "dataLink",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    recorded: CodeYesNoType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    navaid_broadcast: list[VorpropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "navaidBroadcast",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    client_airspace: list[AirspacePropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "clientAirspace",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    client_airport: list[AirportHeliportPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "clientAirport",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    client_route: list[RoutePortionPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "clientRoute",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    client_procedure: list[ProcedurePropertyType2 | None] = field(
        default_factory=list,
        metadata={
            "name": "clientProcedure",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    client_holding: list[HoldingPatternPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "clientHolding",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    client_aerial_refuelling: list[AerialRefuellingPropertyType | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "clientAerialRefuelling",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
    )
    extension: list[InformationServiceTimeSliceType.Extension] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )

    @dataclass(kw_only=True)
    class Extension:
        owns: bool = field(
            default=False,
            metadata={
                "type": "Attribute",
            },
        )

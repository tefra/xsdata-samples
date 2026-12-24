from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.airport_heliport_property_type import (
    AirportHeliportPropertyType,
)
from aixm.models.callsign_detail_property_type import (
    CallsignDetailPropertyType,
)
from aixm.models.code_facility_ranking_type import CodeFacilityRankingType
from aixm.models.code_flight_destination_type import CodeFlightDestinationType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.contact_information_property_type import (
    ContactInformationPropertyType,
)
from aixm.models.elevated_point_property_type import ElevatedPointPropertyType
from aixm.models.fuel_property_type import FuelPropertyType
from aixm.models.nitrogen_property_type import NitrogenPropertyType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.oil_property_type import OilPropertyType
from aixm.models.oxygen_property_type import OxygenPropertyType
from aixm.models.radio_communication_channel_property_type import (
    RadioCommunicationChannelPropertyType,
)
from aixm.models.service_operational_status_property_type import (
    ServiceOperationalStatusPropertyType,
)
from aixm.models.text_name_type import TextNameType
from aixm.models.unit_property_type import UnitPropertyType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportSuppliesServiceTimeSliceType(AbstractAixmtimeSliceType):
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
    airport_heliport: list[AirportHeliportPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "airportHeliport",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    fuel_supply: list[FuelPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "fuelSupply",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    oil_supply: list[OilPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "oilSupply",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    nitrogen_supply: list[NitrogenPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "nitrogenSupply",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    oxygen_supply: list[OxygenPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "oxygenSupply",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[AirportSuppliesServiceTimeSliceType.Extension] = field(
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

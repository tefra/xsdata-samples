from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.airport_heliport_availability_property_type import (
    AirportHeliportAvailabilityPropertyType,
)
from aixm.models.airport_heliport_contamination_property_type import (
    AirportHeliportContaminationPropertyType,
)
from aixm.models.airport_heliport_responsibility_organisation_property_type import (
    AirportHeliportResponsibilityOrganisationPropertyType,
)
from aixm.models.altimeter_source_property_type import (
    AltimeterSourcePropertyType,
)
from aixm.models.city_property_type import CityPropertyType
from aixm.models.code_airport_heliport_designator_type import (
    CodeAirportHeliportDesignatorType,
)
from aixm.models.code_airport_heliport_type import CodeAirportHeliportType
from aixm.models.code_iatatype import CodeIatatype
from aixm.models.code_icaotype import CodeIcaotype
from aixm.models.code_military_operations_type import (
    CodeMilitaryOperationsType,
)
from aixm.models.code_vertical_datum_type import CodeVerticalDatumType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.contact_information_property_type import (
    ContactInformationPropertyType,
)
from aixm.models.date_type import DateType
from aixm.models.date_year_type import DateYearType
from aixm.models.elevated_point_property_type import ElevatedPointPropertyType
from aixm.models.elevated_surface_property_type import (
    ElevatedSurfacePropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.text_name_type import TextNameType
from aixm.models.val_angle_type import ValAngleType
from aixm.models.val_distance_vertical_type import ValDistanceVerticalType
from aixm.models.val_fltype import ValFltype
from aixm.models.val_magnetic_variation_change_type import (
    ValMagneticVariationChangeType,
)
from aixm.models.val_magnetic_variation_type import ValMagneticVariationType
from aixm.models.val_temperature_type import ValTemperatureType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirportHeliportTimeSliceType(AbstractAixmtimeSliceType):
    designator: CodeAirportHeliportDesignatorType | None = field(
        default=None,
        metadata={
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
    location_indicator_icao: CodeIcaotype | None = field(
        default=None,
        metadata={
            "name": "locationIndicatorICAO",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    designator_iata: CodeIatatype | None = field(
        default=None,
        metadata={
            "name": "designatorIATA",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    type_value: CodeAirportHeliportType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    certified_icao: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "certifiedICAO",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    private_use: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "privateUse",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    control_type: CodeMilitaryOperationsType | None = field(
        default=None,
        metadata={
            "name": "controlType",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    field_elevation: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "fieldElevation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    field_elevation_accuracy: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "fieldElevationAccuracy",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    vertical_datum: CodeVerticalDatumType | None = field(
        default=None,
        metadata={
            "name": "verticalDatum",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    magnetic_variation: ValMagneticVariationType | None = field(
        default=None,
        metadata={
            "name": "magneticVariation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    magnetic_variation_accuracy: ValAngleType | None = field(
        default=None,
        metadata={
            "name": "magneticVariationAccuracy",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    date_magnetic_variation: DateYearType | None = field(
        default=None,
        metadata={
            "name": "dateMagneticVariation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    magnetic_variation_change: ValMagneticVariationChangeType | None = field(
        default=None,
        metadata={
            "name": "magneticVariationChange",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    reference_temperature: ValTemperatureType | None = field(
        default=None,
        metadata={
            "name": "referenceTemperature",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    altimeter_check_location: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "altimeterCheckLocation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    secondary_power_supply: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "secondaryPowerSupply",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    wind_direction_indicator: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "windDirectionIndicator",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    landing_direction_indicator: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "landingDirectionIndicator",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    transition_altitude: ValDistanceVerticalType | None = field(
        default=None,
        metadata={
            "name": "transitionAltitude",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    transition_level: ValFltype | None = field(
        default=None,
        metadata={
            "name": "transitionLevel",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    lowest_temperature: ValTemperatureType | None = field(
        default=None,
        metadata={
            "name": "lowestTemperature",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    abandoned: CodeYesNoType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    certification_date: DateType | None = field(
        default=None,
        metadata={
            "name": "certificationDate",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    certification_expiration_date: DateType | None = field(
        default=None,
        metadata={
            "name": "certificationExpirationDate",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    contaminant: list[AirportHeliportContaminationPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    served_city: list[CityPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "servedCity",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    responsible_organisation: (
        AirportHeliportResponsibilityOrganisationPropertyType | None
    ) = field(
        default=None,
        metadata={
            "name": "responsibleOrganisation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    arp: ElevatedPointPropertyType | None = field(
        default=None,
        metadata={
            "name": "ARP",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    aviation_boundary: ElevatedSurfacePropertyType | None = field(
        default=None,
        metadata={
            "name": "aviationBoundary",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    altimeter_source: list[AltimeterSourcePropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "altimeterSource",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    contact: list[ContactInformationPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    availability: list[AirportHeliportAvailabilityPropertyType | None] = field(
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
    extension: list[AirportHeliportTimeSliceType.Extension] = field(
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

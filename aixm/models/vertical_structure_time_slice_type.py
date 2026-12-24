from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.code_vertical_structure_type import CodeVerticalStructureType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.ground_light_system_property_type import (
    GroundLightSystemPropertyType,
)
from aixm.models.marker_beacon_property_type import MarkerBeaconPropertyType
from aixm.models.navaid_equipment_property_type import (
    NavaidEquipmentPropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.organisation_authority_property_type import (
    OrganisationAuthorityPropertyType,
)
from aixm.models.passenger_service_property_type import (
    PassengerServicePropertyType,
)
from aixm.models.service_property_type import ServicePropertyType
from aixm.models.special_navigation_station_property_type import (
    SpecialNavigationStationPropertyType,
)
from aixm.models.text_name_type import TextNameType
from aixm.models.unit_property_type import UnitPropertyType
from aixm.models.val_distance_type import ValDistanceType
from aixm.models.vertical_structure_lighting_status_property_type import (
    VerticalStructureLightingStatusPropertyType,
)
from aixm.models.vertical_structure_part_property_type import (
    VerticalStructurePartPropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class VerticalStructureTimeSliceType(AbstractAixmtimeSliceType):
    name: TextNameType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    type_value: CodeVerticalStructureType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    lighted: CodeYesNoType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    marking_icaostandard: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "markingICAOStandard",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    group: CodeYesNoType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    length: ValDistanceType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    width: ValDistanceType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    radius: ValDistanceType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    lighting_icaostandard: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "lightingICAOStandard",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    synchronised_lighting: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "synchronisedLighting",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    marker: MarkerBeaconPropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    part: list[VerticalStructurePartPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    hosted_passenger_service: list[PassengerServicePropertyType | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "hostedPassengerService",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
    )
    supported_ground_light: list[GroundLightSystemPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "supportedGroundLight",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    hosted_navaid_equipment: list[NavaidEquipmentPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "hostedNavaidEquipment",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    hosted_special_nav_station: list[
        SpecialNavigationStationPropertyType | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "hostedSpecialNavStation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    hosted_unit: list[UnitPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "hostedUnit",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    hosted_organisation: list[OrganisationAuthorityPropertyType | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "hostedOrganisation",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
    )
    supported_service: list[ServicePropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "supportedService",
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
    lighting_availability: list[
        VerticalStructureLightingStatusPropertyType | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "lightingAvailability",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[VerticalStructureTimeSliceType.Extension] = field(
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

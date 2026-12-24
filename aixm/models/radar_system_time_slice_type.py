from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.airport_heliport_property_type import (
    AirportHeliportPropertyType,
)
from aixm.models.code_radar_service_type import CodeRadarServiceType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.elevated_point_property_type import ElevatedPointPropertyType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.organisation_authority_property_type import (
    OrganisationAuthorityPropertyType,
)
from aixm.models.radar_component_property_type import (
    RadarComponentPropertyType,
)
from aixm.models.runway_property_type import RunwayPropertyType
from aixm.models.text_designator_type import TextDesignatorType
from aixm.models.text_name_type import TextNameType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RadarSystemTimeSliceType(AbstractAixmtimeSliceType):
    type_value: CodeRadarServiceType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    model: TextNameType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    general_terrain_monitor: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "generalTerrainMonitor",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    broadcast_identifier: TextDesignatorType | None = field(
        default=None,
        metadata={
            "name": "broadcastIdentifier",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    radar_equipment: list[RadarComponentPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "radarEquipment",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    office: list[OrganisationAuthorityPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    airport_heliport: AirportHeliportPropertyType | None = field(
        default=None,
        metadata={
            "name": "airportHeliport",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    parrunway: list[RunwayPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "PARRunway",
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
    annotation: list[NotePropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[RadarSystemTimeSliceType.Extension] = field(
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

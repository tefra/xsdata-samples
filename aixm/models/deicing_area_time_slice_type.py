from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.aircraft_stand_property_type import AircraftStandPropertyType
from aixm.models.apron_area_availability_property_type import (
    ApronAreaAvailabilityPropertyType,
)
from aixm.models.apron_property_type import ApronPropertyType
from aixm.models.elevated_surface_property_type import (
    ElevatedSurfacePropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.surface_characteristics_property_type import (
    SurfaceCharacteristicsPropertyType,
)
from aixm.models.taxiway_property_type import TaxiwayPropertyType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DeicingAreaTimeSliceType(AbstractAixmtimeSliceType):
    associated_apron: ApronPropertyType | None = field(
        default=None,
        metadata={
            "name": "associatedApron",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    taxiway_location: TaxiwayPropertyType | None = field(
        default=None,
        metadata={
            "name": "taxiwayLocation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    stand_location: AircraftStandPropertyType | None = field(
        default=None,
        metadata={
            "name": "standLocation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    surface_properties: SurfaceCharacteristicsPropertyType | None = field(
        default=None,
        metadata={
            "name": "surfaceProperties",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extent: ElevatedSurfacePropertyType | None = field(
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
    availability: list[ApronAreaAvailabilityPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[DeicingAreaTimeSliceType.Extension] = field(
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

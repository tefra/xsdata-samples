from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.airport_heliport_property_type import (
    AirportHeliportPropertyType,
)
from aixm.models.code_runway_type import CodeRunwayType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.runway_contamination_property_type import (
    RunwayContaminationPropertyType,
)
from aixm.models.runway_section_contamination_property_type import (
    RunwaySectionContaminationPropertyType,
)
from aixm.models.surface_characteristics_property_type import (
    SurfaceCharacteristicsPropertyType,
)
from aixm.models.text_designator_type import TextDesignatorType
from aixm.models.val_distance_signed_type import ValDistanceSignedType
from aixm.models.val_distance_type import ValDistanceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayTimeSliceType(AbstractAixmtimeSliceType):
    designator: TextDesignatorType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    type_value: CodeRunwayType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    nominal_length: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "nominalLength",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    length_accuracy: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "lengthAccuracy",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    nominal_width: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "nominalWidth",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    width_accuracy: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "widthAccuracy",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    width_shoulder: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "widthShoulder",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    length_strip: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "lengthStrip",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    width_strip: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "widthStrip",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    length_offset: ValDistanceSignedType | None = field(
        default=None,
        metadata={
            "name": "lengthOffset",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    width_offset: ValDistanceSignedType | None = field(
        default=None,
        metadata={
            "name": "widthOffset",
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
    surface_properties: SurfaceCharacteristicsPropertyType | None = field(
        default=None,
        metadata={
            "name": "surfaceProperties",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    associated_airport_heliport: AirportHeliportPropertyType | None = field(
        default=None,
        metadata={
            "name": "associatedAirportHeliport",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    overall_contaminant: list[RunwayContaminationPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "overallContaminant",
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
    area_contaminant: list[RunwaySectionContaminationPropertyType | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "areaContaminant",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
    )
    extension: list[RunwayTimeSliceType.Extension] = field(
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

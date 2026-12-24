from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.code_rvrreading_type import CodeRvrreadingType
from aixm.models.elevated_point_property_type import ElevatedPointPropertyType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.runway_direction_property_type import (
    RunwayDirectionPropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayVisualRangeTimeSliceType(AbstractAixmtimeSliceType):
    reading_position: CodeRvrreadingType | None = field(
        default=None,
        metadata={
            "name": "readingPosition",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    associated_runway_direction: list[RunwayDirectionPropertyType | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "associatedRunwayDirection",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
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
    extension: list[RunwayVisualRangeTimeSliceType.Extension] = field(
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

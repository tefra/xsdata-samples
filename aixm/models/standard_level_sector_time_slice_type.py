from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.airspace_property_type import AirspacePropertyType
from aixm.models.code_flight_rule_type import CodeFlightRuleType
from aixm.models.code_north_reference_type import CodeNorthReferenceType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.standard_level_column_property_type import (
    StandardLevelColumnPropertyType,
)
from aixm.models.val_bearing_type import ValBearingType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class StandardLevelSectorTimeSliceType(AbstractAixmtimeSliceType):
    flight_rule: CodeFlightRuleType | None = field(
        default=None,
        metadata={
            "name": "flightRule",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    from_track: ValBearingType | None = field(
        default=None,
        metadata={
            "name": "fromTrack",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    to_track: ValBearingType | None = field(
        default=None,
        metadata={
            "name": "toTrack",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    angle_type: CodeNorthReferenceType | None = field(
        default=None,
        metadata={
            "name": "angleType",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    applicable_airspace: list[AirspacePropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "applicableAirspace",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    applicable_level_column: StandardLevelColumnPropertyType | None = field(
        default=None,
        metadata={
            "name": "applicableLevelColumn",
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
    extension: list[StandardLevelSectorTimeSliceType.Extension] = field(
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

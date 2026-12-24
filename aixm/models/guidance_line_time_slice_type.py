from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.aircraft_stand_property_type import AircraftStandPropertyType
from aixm.models.apron_property_type import ApronPropertyType
from aixm.models.code_direction_type import CodeDirectionType
from aixm.models.code_guidance_line_type import CodeGuidanceLineType
from aixm.models.elevated_curve_property_type import ElevatedCurvePropertyType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.runway_centreline_point_property_type import (
    RunwayCentrelinePointPropertyType,
)
from aixm.models.taxiway_property_type import TaxiwayPropertyType
from aixm.models.text_name_type import TextNameType
from aixm.models.touch_down_lift_off_property_type import (
    TouchDownLiftOffPropertyType,
)
from aixm.models.val_speed_type import ValSpeedType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class GuidanceLineTimeSliceType(AbstractAixmtimeSliceType):
    designator: TextNameType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    type_value: CodeGuidanceLineType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    max_speed: ValSpeedType | None = field(
        default=None,
        metadata={
            "name": "maxSpeed",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    usage_direction: CodeDirectionType | None = field(
        default=None,
        metadata={
            "name": "usageDirection",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    connected_touch_down_lift_off: list[
        TouchDownLiftOffPropertyType | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "connectedTouchDownLiftOff",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    connected_runway_centreline_point: list[
        RunwayCentrelinePointPropertyType | None
    ] = field(
        default_factory=list,
        metadata={
            "name": "connectedRunwayCentrelinePoint",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    connected_apron: list[ApronPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "connectedApron",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    connected_stand: list[AircraftStandPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "connectedStand",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extent: ElevatedCurvePropertyType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    connected_taxiway: list[TaxiwayPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "connectedTaxiway",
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
    extension: list[GuidanceLineTimeSliceType.Extension] = field(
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

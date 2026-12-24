from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_segment_point_type import AbstractSegmentPointType
from aixm.models.airport_heliport_property_type import (
    AirportHeliportPropertyType,
)
from aixm.models.code_aerial_refuelling_point_type import (
    CodeAerialRefuellingPointType,
)
from aixm.models.code_atcreporting_type import CodeAtcreportingType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.designated_point_property_type import (
    DesignatedPointPropertyType,
)
from aixm.models.navaid_property_type import NavaidPropertyType
from aixm.models.no_sequence_type import NoSequenceType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.point_property_type_2 import PointPropertyType2
from aixm.models.point_reference_property_type import (
    PointReferencePropertyType,
)
from aixm.models.radio_frequency_area_property_type import (
    RadioFrequencyAreaPropertyType,
)
from aixm.models.runway_centreline_point_property_type import (
    RunwayCentrelinePointPropertyType,
)
from aixm.models.touch_down_lift_off_property_type import (
    TouchDownLiftOffPropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AerialRefuellingPointType(AbstractSegmentPointType):
    reporting_atc: CodeAtcreportingType | None = field(
        default=None,
        metadata={
            "name": "reportingATC",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    fly_over: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "flyOver",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    waypoint: CodeYesNoType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    radar_guidance: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "radarGuidance",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    facility_makeup: list[PointReferencePropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "facilityMakeup",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    choice: (
        DesignatedPointPropertyType
        | NavaidPropertyType
        | PointPropertyType2
        | RunwayCentrelinePointPropertyType
        | TouchDownLiftOffPropertyType
        | AirportHeliportPropertyType
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "pointChoice_fixDesignatedPoint",
                    "type": DesignatedPointPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "pointChoice_navaidSystem",
                    "type": NavaidPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "pointChoice_position",
                    "type": PointPropertyType2,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "pointChoice_runwayPoint",
                    "type": RunwayCentrelinePointPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "pointChoice_aimingPoint",
                    "type": TouchDownLiftOffPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
                {
                    "name": "pointChoice_airportReferencePoint",
                    "type": AirportHeliportPropertyType,
                    "namespace": "http://www.aixm.aero/schema/5.1.1",
                    "nillable": True,
                },
            ),
        },
    )
    extended_service_volume: RadioFrequencyAreaPropertyType | None = field(
        default=None,
        metadata={
            "name": "extendedServiceVolume",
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
    sequence: NoSequenceType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    usage_type: CodeAerialRefuellingPointType | None = field(
        default=None,
        metadata={
            "name": "usageType",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[AerialRefuellingPointType.Extension] = field(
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

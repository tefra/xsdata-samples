from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.airport_heliport_property_type import (
    AirportHeliportPropertyType,
)
from aixm.models.code_course_quality_ilstype import CodeCourseQualityIlstype
from aixm.models.code_integrity_level_ilstype import CodeIntegrityLevelIlstype
from aixm.models.code_navaid_designator_type import CodeNavaidDesignatorType
from aixm.models.code_navaid_purpose_type import CodeNavaidPurposeType
from aixm.models.code_navaid_service_type import CodeNavaidServiceType
from aixm.models.code_signal_performance_ilstype import (
    CodeSignalPerformanceIlstype,
)
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.elevated_point_property_type import ElevatedPointPropertyType
from aixm.models.navaid_component_property_type import (
    NavaidComponentPropertyType,
)
from aixm.models.navaid_operational_status_property_type import (
    NavaidOperationalStatusPropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.runway_direction_property_type import (
    RunwayDirectionPropertyType,
)
from aixm.models.text_name_type import TextNameType
from aixm.models.touch_down_lift_off_property_type import (
    TouchDownLiftOffPropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class NavaidTimeSliceType(AbstractAixmtimeSliceType):
    type_value: CodeNavaidServiceType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    designator: CodeNavaidDesignatorType | None = field(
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
    flight_checked: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "flightChecked",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    purpose: CodeNavaidPurposeType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    signal_performance: CodeSignalPerformanceIlstype | None = field(
        default=None,
        metadata={
            "name": "signalPerformance",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    course_quality: CodeCourseQualityIlstype | None = field(
        default=None,
        metadata={
            "name": "courseQuality",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    integrity_level: CodeIntegrityLevelIlstype | None = field(
        default=None,
        metadata={
            "name": "integrityLevel",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    touch_down_lift_off: list[TouchDownLiftOffPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "touchDownLiftOff",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    navaid_equipment: list[NavaidComponentPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "navaidEquipment",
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
    runway_direction: list[RunwayDirectionPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "runwayDirection",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    served_airport: list[AirportHeliportPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "servedAirport",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    availability: list[NavaidOperationalStatusPropertyType | None] = field(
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
    extension: list[NavaidTimeSliceType.Extension] = field(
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

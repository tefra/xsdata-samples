from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.code_icaocountry_type import CodeIcaocountryType
from aixm.models.code_reference_path_identifier_type import (
    CodeReferencePathIdentifierType,
)
from aixm.models.code_route_indicator_type import CodeRouteIndicatorType
from aixm.models.no_sequence_type import NoSequenceType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.val_alarm_limit_type import ValAlarmLimitType
from aixm.models.val_distance_type import ValDistanceType
from aixm.models.val_hex_type import ValHexType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FasdataBlockType(AbstractAixmobjectType):
    class Meta:
        name = "FASDataBlockType"

    horizontal_alarm_limit: ValAlarmLimitType | None = field(
        default=None,
        metadata={
            "name": "horizontalAlarmLimit",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    vertical_alarm_limit: ValAlarmLimitType | None = field(
        default=None,
        metadata={
            "name": "verticalAlarmLimit",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    threshold_course_width: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "thresholdCourseWidth",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    length_offset: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "lengthOffset",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    crcremainder: ValHexType | None = field(
        default=None,
        metadata={
            "name": "CRCRemainder",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    operation_type: NoSequenceType | None = field(
        default=None,
        metadata={
            "name": "operationType",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    service_provider_sbas: NoSequenceType | None = field(
        default=None,
        metadata={
            "name": "serviceProviderSBAS",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    approach_performance_designator: NoSequenceType | None = field(
        default=None,
        metadata={
            "name": "approachPerformanceDesignator",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    route_indicator: CodeRouteIndicatorType | None = field(
        default=None,
        metadata={
            "name": "routeIndicator",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    reference_path_data_selector: NoSequenceType | None = field(
        default=None,
        metadata={
            "name": "referencePathDataSelector",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    reference_path_identifier: CodeReferencePathIdentifierType | None = field(
        default=None,
        metadata={
            "name": "referencePathIdentifier",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    code_icao: CodeIcaocountryType | None = field(
        default=None,
        metadata={
            "name": "codeICAO",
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
    extension: list[FasdataBlockType.Extension] = field(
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

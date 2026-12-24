from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.code_day_type import CodeDayType
from aixm.models.code_time_event_combination_type import (
    CodeTimeEventCombinationType,
)
from aixm.models.code_time_event_type import CodeTimeEventType
from aixm.models.code_time_reference_type import CodeTimeReferenceType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.date_month_day_type import DateMonthDayType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.time_type_2 import TimeType2
from aixm.models.val_duration_type import ValDurationType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TimesheetType(AbstractAixmobjectType):
    time_reference: CodeTimeReferenceType | None = field(
        default=None,
        metadata={
            "name": "timeReference",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    start_date: DateMonthDayType | None = field(
        default=None,
        metadata={
            "name": "startDate",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    end_date: DateMonthDayType | None = field(
        default=None,
        metadata={
            "name": "endDate",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    day: CodeDayType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    day_til: CodeDayType | None = field(
        default=None,
        metadata={
            "name": "dayTil",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    start_time: TimeType2 | None = field(
        default=None,
        metadata={
            "name": "startTime",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    start_event: CodeTimeEventType | None = field(
        default=None,
        metadata={
            "name": "startEvent",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    start_time_relative_event: ValDurationType | None = field(
        default=None,
        metadata={
            "name": "startTimeRelativeEvent",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    start_event_interpretation: CodeTimeEventCombinationType | None = field(
        default=None,
        metadata={
            "name": "startEventInterpretation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    end_time: TimeType2 | None = field(
        default=None,
        metadata={
            "name": "endTime",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    end_event: CodeTimeEventType | None = field(
        default=None,
        metadata={
            "name": "endEvent",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    end_time_relative_event: ValDurationType | None = field(
        default=None,
        metadata={
            "name": "endTimeRelativeEvent",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    end_event_interpretation: CodeTimeEventCombinationType | None = field(
        default=None,
        metadata={
            "name": "endEventInterpretation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    daylight_saving_adjust: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "daylightSavingAdjust",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    excluded: CodeYesNoType | None = field(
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
    extension: list[TimesheetType.Extension] = field(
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

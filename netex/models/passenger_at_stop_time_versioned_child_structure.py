from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlTime

from .check_constraint_ref import CheckConstraintRef
from .check_process_type_enumeration import CheckProcessTypeEnumeration
from .multilingual_string import MultilingualString
from .passing_time_versioned_child_structure import (
    PassingTimeVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerAtStopTimeVersionedChildStructure(
    PassingTimeVersionedChildStructure
):
    """
    Type for PASSENGER AT STOP TIME.

    Attributes:
        description: Description of PASSENGER AT STOP TIME.
        earliest_time: Earliest time that passenger should be at stop
            for specified process, e.g. baggage check in, customs etc.
        earliest_day_offset: Number of days after the starting time of
            the journey if not same calendar day. Default is 0 for same
            day.
        latest_time: Latest time that passenger should be at stop for
            specified process.
        latest_day_offset: Number of days after the starting time of the
            journey.
        check_constraint_ref:
        check_constraint_process: Nature of process.
    """

    class Meta:
        name = "PassengerAtStopTime_VersionedChildStructure"

    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    earliest_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "EarliestTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    earliest_day_offset: int | None = field(
        default=None,
        metadata={
            "name": "EarliestDayOffset",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "0",
        },
    )
    latest_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "LatestTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    latest_day_offset: int | None = field(
        default=None,
        metadata={
            "name": "LatestDayOffset",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "0",
        },
    )
    check_constraint_ref: CheckConstraintRef | None = field(
        default=None,
        metadata={
            "name": "CheckConstraintRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    check_constraint_process: CheckProcessTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "CheckConstraintProcess",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

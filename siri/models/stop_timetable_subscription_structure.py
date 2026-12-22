from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from siri.models.abstract_subscription_structure import (
    AbstractSubscriptionStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.stop_timetable_request_1 import StopTimetableRequest1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopTimetableSubscriptionStructure(AbstractSubscriptionStructure):
    """
    Subscription Request for Stop Timetables.

    :ivar stop_timetable_request:
    :ivar incremental_updates: Whether the producer should return the
        complete set of current data, or only provide updates to the
        last data returned, i.e. additions, modifications and deletions.
        If false each subscription response will contain the full
        information as specified in this request.
    :ivar change_before_updates: The amount of change to the arrival or
        departure time that can happen before an update is sent (i.e. if
        ChangeBeforeUpdate is set to 2 minutes, the subscriber will not
        be told that a bus is 30 seconds delayed - an update will only
        be sent when the bus is at least 2 minutes delayed). Default is
        zero - all changes will be sent regardless.
    :ivar extensions:
    """

    stop_timetable_request: StopTimetableRequest1 = field(
        metadata={
            "name": "StopTimetableRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    incremental_updates: bool | None = field(
        default=None,
        metadata={
            "name": "IncrementalUpdates",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    change_before_updates: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "ChangeBeforeUpdates",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_inclusive": XmlDuration("PT0S"),
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

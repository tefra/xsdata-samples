from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.stop_place_status_enumeration import (
    StopPlaceStatusEnumeration,
)
from siri.models.stop_point_status_time_scope import StopPointStatusTimeScope
from siri.models.stop_refs import StopRefs

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ChangeOfStopPointStatus:
    """
    :ivar stop_refs:
    :ivar time_scope:
    :ivar status: New status of the stop (valid for all journeys/calls
        using it)
    """

    stop_refs: StopRefs = field(
        metadata={
            "name": "StopRefs",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    time_scope: StopPointStatusTimeScope = field(
        metadata={
            "name": "TimeScope",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    status: StopPlaceStatusEnumeration = field(
        metadata={
            "name": "Status",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )

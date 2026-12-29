from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassMeetingPointServiceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    MeetingPointService.
    """

    CUSTOMER_SERVICE = "CustomerService"
    MEETING_POINT_SERVICE = "MeetingPointService"

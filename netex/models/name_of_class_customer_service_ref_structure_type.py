from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassCustomerServiceRefStructureType(StrEnum):
    COMPLAINTS_SERVICE = "ComplaintsService"
    CUSTOMER_SERVICE = "CustomerService"
    LEFT_LUGGAGE_SERVICE = "LeftLuggageService"
    LOST_PROPERTY_SERVICE = "LostPropertyService"
    MEETING_POINT_SERVICE = "MeetingPointService"

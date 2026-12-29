from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassLocalServiceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    LocalService.
    """

    ASSISTANCE_BOOKING_SERVICE = "AssistanceBookingService"
    ASSISTANCE_SERVICE = "AssistanceService"
    CATERING_SERVICE = "CateringService"
    COMMUNICATION_SERVICE = "CommunicationService"
    COMPLAINTS_SERVICE = "ComplaintsService"
    CUSTOMER_SERVICE = "CustomerService"
    HIRE_SERVICE = "HireService"
    LEFT_LUGGAGE_SERVICE = "LeftLuggageService"
    LOST_PROPERTY_SERVICE = "LostPropertyService"
    LUGGAGE_SERVICE = "LuggageService"
    MEETING_POINT_SERVICE = "MeetingPointService"
    MONEY_SERVICE = "MoneyService"
    RETAIL_SERVICE = "RetailService"
    TICKETING_SERVICE = "TicketingService"

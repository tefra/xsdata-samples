from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class PurchaseMomentEnumeration(StrEnum):
    """
    Allowed values for Purchase Moment.

    Attributes:
        ON_RESERVATION: Purchase must be made on reservation in advance
            of travel.
        IN_ADVANCE: Purchase can be made in advance of travel.
        IN_ADVANCE_ONLY: Purchase can only be made in advance of travel
            (e.g. for season ticket or advance ticket).
        BEFORE_BOARDING: Purchase can be made before boarding transport
            vehicle.
        BEFORE_BOARDING_ONLY: Purchase must be made before boarding
            transport vehicle.
        ON_BOARDING: Purchase can be made on boarding transport vehicle.
        ON_BOARDING_ONLY: Purchase can only be made on boarding
            transport vehicle.
        AFTER_BOARDING: Purchase can be made after boarding transport
            vehicle.
        ON_CHECK_IN: Purchase can be made on entering transport system.
        ON_CHECK_OUT: Purchase can be made on leaving transport system.
        SUBSCRIPTION_ONLY: Purchase can only be made on subscription.
        NO_TICKET_REQUIRED: No ticket is required.
        OTHER: Other moment of Purchase
    """

    ON_RESERVATION = "onReservation"
    IN_ADVANCE = "inAdvance"
    IN_ADVANCE_ONLY = "inAdvanceOnly"
    BEFORE_BOARDING = "beforeBoarding"
    BEFORE_BOARDING_ONLY = "beforeBoardingOnly"
    ON_BOARDING = "onBoarding"
    ON_BOARDING_ONLY = "onBoardingOnly"
    AFTER_BOARDING = "afterBoarding"
    ON_CHECK_IN = "onCheckIn"
    ON_CHECK_OUT = "onCheckOut"
    SUBSCRIPTION_ONLY = "subscriptionOnly"
    NO_TICKET_REQUIRED = "noTicketRequired"
    OTHER = "other"

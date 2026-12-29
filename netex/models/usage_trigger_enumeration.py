from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class UsageTriggerEnumeration(StrEnum):
    """
    Allowed values for Usage Trigger.

    Attributes:
        ENROLMENT: Validity period starts when user registers (e.g.
            creates a customer account).
        RESERVATION: Validity period starts when user makes a
            reservation.
        PURCHASE: Validity period starts when user makes a purchase.
        FULFILMENT: Validity period starts when user collects their
            travel documents.
        ACTIVATION: Validity period starts when user activates a
            product.
        SPECIFIED_START_DATE: Validity period starts on date specified
            on product..
        START_OUTBOUND_RIDE: Validity period starts on commencement of
            outbound trip.
        END_OUTBOUND_RIDE: Validity period starts on completion of
            outbound trip of a return or multi-part trip.
        START_RETURN_RIDE: Validity period starts on commencement of
            return trip.
        START_OF_PERIOD: Validity period starts at beginning of interval
            specified for product (e.g. every month for a monthly pass
            that renews automatically).
        DAY_OFFSET_BEFORE_CALENDAR_PERIOD: Validity period starts a
            specified number of days before beginning of specified start
            date.
    """

    ENROLMENT = "enrolment"
    RESERVATION = "reservation"
    PURCHASE = "purchase"
    FULFILMENT = "fulfilment"
    ACTIVATION = "activation"
    SPECIFIED_START_DATE = "specifiedStartDate"
    START_OUTBOUND_RIDE = "startOutboundRide"
    END_OUTBOUND_RIDE = "endOutboundRide"
    START_RETURN_RIDE = "startReturnRide"
    START_OF_PERIOD = "startOfPeriod"
    DAY_OFFSET_BEFORE_CALENDAR_PERIOD = "dayOffsetBeforeCalendarPeriod"

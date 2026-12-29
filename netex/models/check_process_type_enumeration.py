from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class CheckProcessTypeEnumeration(StrEnum):
    """
    Allowed values for a CHECK CONSTRAINT process.

    Attributes:
        NONE:
        UNKNOWN:
        BOARDING:
        ALIGHTING:
        TICKET_PURCHASE:
        TICKET_COLLECTION:
        TICKET_VALIDATION:
        BAGGAGE_CHECK_IN:
        CHECK_IN:
        CHECK_OUT:
        CHECKOUT_1: DEPRECATED
        OVERSIZE_BAGGAGE_CHECK_IN:
        OVERSIZE_BAGGAGE_RECLAIM:
        BAGGAGE_RECLAIM:
        LEFT_LUGGAGE_DEPOSIT:
        LEFT_LUGGAGE_RECLAIM:
        FIRSTCLASS_CHECKIN:
        SPECIAL_NEEDS_CHECKIN:
        BAGGAGE_SECURITY_CHECK:
        SECURITY_CHECK:
        OUTGOING_PASSPORT_CONTROL:
        INCOMING_PASSPORT_CONTROL:
        FASTTRACK_DEPARTURES:
        FASTTRACK_ARRIVALS:
        INCOMING_DUTY_FREE:
        OUTGOING_DUTY_FREE:
        TAX_REFUNDS:
        OUTGOING_CUSTOMS:
        INCOMING_CUSTOMS:
        WAIT_FOR_LIFT:
        INGRESS:
        EGRESS:
        QUEUE:
        VEHICLE_LOADING:
        VEHICLE_UNLOADING:
        OTHER:
    """

    NONE = "none"
    UNKNOWN = "unknown"
    BOARDING = "boarding"
    ALIGHTING = "alighting"
    TICKET_PURCHASE = "ticketPurchase"
    TICKET_COLLECTION = "ticketCollection"
    TICKET_VALIDATION = "ticketValidation"
    BAGGAGE_CHECK_IN = "baggageCheckIn"
    CHECK_IN = "checkIn"
    CHECK_OUT = "checkOut"
    CHECKOUT_1 = "checkout"
    OVERSIZE_BAGGAGE_CHECK_IN = "oversizeBaggageCheckIn"
    OVERSIZE_BAGGAGE_RECLAIM = "oversizeBaggageReclaim"
    BAGGAGE_RECLAIM = "baggageReclaim"
    LEFT_LUGGAGE_DEPOSIT = "leftLuggageDeposit"
    LEFT_LUGGAGE_RECLAIM = "leftLuggageReclaim"
    FIRSTCLASS_CHECKIN = "firstclassCheckin"
    SPECIAL_NEEDS_CHECKIN = "specialNeedsCheckin"
    BAGGAGE_SECURITY_CHECK = "baggageSecurityCheck"
    SECURITY_CHECK = "securityCheck"
    OUTGOING_PASSPORT_CONTROL = "outgoingPassportControl"
    INCOMING_PASSPORT_CONTROL = "incomingPassportControl"
    FASTTRACK_DEPARTURES = "fasttrackDepartures"
    FASTTRACK_ARRIVALS = "fasttrackArrivals"
    INCOMING_DUTY_FREE = "incomingDutyFree"
    OUTGOING_DUTY_FREE = "outgoingDutyFree"
    TAX_REFUNDS = "taxRefunds"
    OUTGOING_CUSTOMS = "outgoingCustoms"
    INCOMING_CUSTOMS = "incomingCustoms"
    WAIT_FOR_LIFT = "waitForLift"
    INGRESS = "ingress"
    EGRESS = "egress"
    QUEUE = "queue"
    VEHICLE_LOADING = "vehicleLoading"
    VEHICLE_UNLOADING = "vehicleUnloading"
    OTHER = "other"

from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFareDebitRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    FareDebit.
    """

    BOOKING_DEBIT = "BookingDebit"
    FARE_PRODUCT_SALE_DEBIT = "FareProductSaleDebit"
    OFFENCE_DEBIT = "OffenceDebit"
    OTHER_DEBIT = "OtherDebit"
    TRIP_DEBIT = "TripDebit"

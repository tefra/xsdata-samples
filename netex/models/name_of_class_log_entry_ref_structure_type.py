from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassLogEntryRefStructureType(StrEnum):
    BOOKING_DEBIT = "BookingDebit"
    FARE_PRODUCT_SALE_DEBIT = "FareProductSaleDebit"
    OFFENCE_DEBIT = "OffenceDebit"
    OFFERED_TRAVEL_SPECIFICATION = "OfferedTravelSpecification"
    OTHER_DEBIT = "OtherDebit"
    PARKING_BAY_CONDITION = "ParkingBayCondition"
    RENTAL_AVAILABILITY = "RentalAvailability"
    REQUESTED_TRAVEL_SPECIFICATION = "RequestedTravelSpecification"
    SALES_TRANSACTION = "SalesTransaction"
    TRAVEL_SPECIFICATION = "TravelSpecification"
    TRIP_DEBIT = "TripDebit"

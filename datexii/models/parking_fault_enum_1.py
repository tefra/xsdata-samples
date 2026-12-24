from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class ParkingFaultEnum1(StrEnum):
    COMMUNICATIONS_FAILURE = "communicationsFailure"
    BARRIER_MALFUNCTION = "barrierMalfunction"
    ENTRANCE_EXIT_OBSTRUCTED = "entranceExitObstructed"
    ERRONEOUS_OCCUPANCY_INFORMATION = "erroneousOccupancyInformation"
    ERRONEOUS_OCCUPANCY_DISPLAYED = "erroneousOccupancyDisplayed"
    PAYMENT_MACHINES_INOPERATIVE = "paymentMachinesInoperative"
    RESERVATION_SERVICE_OUT_OF_ORDER = "reservationServiceOutOfOrder"
    NO_PARKING_INFORMATION_AVAILABLE = "noParkingInformationAvailable"
    UNSPECIFIED = "unspecified"
    UNKNOWN = "unknown"
    OTHER = "other"
    EXTENDED = "_extended"

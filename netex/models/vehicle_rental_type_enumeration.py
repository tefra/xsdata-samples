from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class VehicleRentalTypeEnumeration(StrEnum):
    """
    Allowed values for VehiclePRentalModeOfOperation.
    """

    VEHICLE_HIRE = "vehicleHire"
    VEHICLE_LEASE = "vehicleLease"

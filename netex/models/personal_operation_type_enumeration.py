from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class PersonalOperationTypeEnumeration(StrEnum):
    """
    Allowed values for VehiclePoolingModeOfOperation.

    Attributes:
        OWN_CAR:
        PRIVATE_LIFT: +v2.0
    """

    OWN_CAR = "ownCar"
    PRIVATE_LIFT = "privateLift"

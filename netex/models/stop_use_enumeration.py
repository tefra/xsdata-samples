from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class StopUseEnumeration(StrEnum):
    """
    Allowed values for Stop Use.

    Attributes:
        ACCESS: Stop may be used to access transport system.
        INTERCHANGE_ONLY: Stop may only be used for interchange.
            Passengers may not enter or exit the station.
        PASSTHROUGH: Vehicle passes through without stopping.
        NO_BOARDING_OR_ALIGHTING:
    """

    ACCESS = "access"
    INTERCHANGE_ONLY = "interchangeOnly"
    PASSTHROUGH = "passthrough"
    NO_BOARDING_OR_ALIGHTING = "noBoardingOrAlighting"

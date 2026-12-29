from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassMediumAccessDeviceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    MediumAccessDevice.
    """

    EMV_CARD = "EmvCard"
    MEDIUM_ACCESS_DEVICE = "MediumAccessDevice"
    MOBILE_DEVICE = "MobileDevice"
    SMARTCARD = "Smartcard"

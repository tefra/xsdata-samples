from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassMediumAccessDeviceRefStructureType(StrEnum):
    EMV_CARD = "EmvCard"
    MEDIUM_ACCESS_DEVICE = "MediumAccessDevice"
    MOBILE_DEVICE = "MobileDevice"
    SMARTCARD = "Smartcard"

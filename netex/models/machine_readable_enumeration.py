from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class MachineReadableEnumeration(StrEnum):
    """
    Allowed values for MachineReadable.

    Attributes:
        NONE:
        MAGNETIC_STRIP:
        CHIP:
        OCR:
        ANPR: Automatic Number Plate Recognition +v1.2.2
        BAR_CODE:
        QR_CODE:
        SHOT_CODE:
        NFC:
        OTHER:
    """

    NONE = "none"
    MAGNETIC_STRIP = "magneticStrip"
    CHIP = "chip"
    OCR = "ocr"
    ANPR = "anpr"
    BAR_CODE = "barCode"
    QR_CODE = "qrCode"
    SHOT_CODE = "shotCode"
    NFC = "nfc"
    OTHER = "other"

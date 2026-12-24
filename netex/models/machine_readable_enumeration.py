from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class MachineReadableEnumeration(StrEnum):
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

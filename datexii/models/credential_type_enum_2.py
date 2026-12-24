from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


class CredentialTypeEnum2(StrEnum):
    HANGTAG = "hangtag"
    PERMIT = "permit"
    LICENSE_PLATE = "licensePlate"
    TICKET = "ticket"
    ETICKET = "eticket"
    BARCODE = "barcode"
    BLUETOOTH = "bluetooth"
    RFID = "rfid"
    QR_CODE = "qrCode"
    OTHER = "other"
    EXTENDED = "_extended"

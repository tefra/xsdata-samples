from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


class AuthenticationAndIdentificationEnum2(StrEnum):
    ACTIVE_RFIDCHIP = "activeRFIDChip"
    APPS = "apps"
    CALYPSO = "calypso"
    CASH_PAYMENT = "cashPayment"
    CREDIT_CARD = "creditCard"
    DEBIT_CARD = "debitCard"
    MIFARE_CLASSIC = "mifareClassic"
    MIFARE_DESFIRE = "mifareDesfire"
    NFC = "nfc"
    OVER_THE_AIR = "overTheAir"
    PHONE_DIALOG = "phoneDialog"
    PHONE_SMS = "phoneSMS"
    PINPAD = "pinpad"
    PLC = "plc"
    PREPAID_CARD = "prepaidCard"
    RFID = "rfid"
    WEBSITE = "website"
    UNLIMITED_ACCESS = "unlimitedAccess"
    NO_ACCESS = "noAccess"
    EXTENDED = "_extended"

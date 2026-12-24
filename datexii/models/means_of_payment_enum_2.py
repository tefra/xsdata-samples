from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


class MeansOfPaymentEnum2(StrEnum):
    PAYMENT_CREDIT_CARD = "paymentCreditCard"
    CASH_BILLS_ONLY = "cashBillsOnly"
    CASH_COINS_ONLY = "cashCoinsOnly"
    TOLL_TAG = "tollTag"
    MOBILE_ACCOUNT = "mobileAccount"
    CASH_COINS_AND_BILLS = "cashCoinsAndBills"
    PREPAY = "prepay"
    PAYMENT_DEBIT_CARD = "paymentDebitCard"
    PAYMENT_VALUE_CARD = "paymentValueCard"
    NFC = "nfc"
    EMV = "emv"
    QR_CODE = "qrCode"
    WEBSITE = "website"
    UNKNOWN = "unknown"
    EXTENDED = "_extended"

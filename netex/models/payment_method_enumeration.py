from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class PaymentMethodEnumeration(StrEnum):
    """
    Allowed values for Payment method.

    Attributes:
        CASH: Payment in coins or notes accepted.
        CASH_EXACT_CHANGE_ONLY: Payment in coins or notes accepted, must
            be exact amount.
        CASH_AND_CARD: Payment with either cash or debit / credit card
            accepted.
        COIN: Payment in specie (coins) only.
        BANKNOTE: Payment in cash with banknotes (but no coins).
        CHEQUE: Payment with personal Bankers' cheque.
        TRAVELLERS_CHEQUE: Payment with Traveller's cheque.
        POSTAL_ORDER: Payment by Postal order.
        COMPANY_CHEQUE: Payment with Company cheque.
        CREDIT_CARD: Payment by credit card (E.g. Visa, MasterCard,
            etc).
        DEBIT_CARD: Payment by Bank debit card.
        CARDS_ONLY: Payment only with debit or credit card (no cash).
        TRAVEL_CARD: Payment with stored value travel card or smartcard.
        CONTACTLESS_PAYMENT_CARD: NFC Payment by contactless credit or
            debit card
        CONTACTLESS_TRAVEL_CARD: NFC Payment with stored value travel
            card or smartcard .
        DIRECT_DEBIT: Electronic payment by direct debit at retailers
            request from customer's bank account .
        BANK_TRANSFER: Electronic payment from customer account to
            retailers account.
        EPAY_DEVICE: Electronic payment with on device application (e.g.
            ApplePay, GooglePay etc).
        EPAY_ACCOUNT: Electronic payment direct from account (e.g.
            PayPal etc).
        SMS: Payment by SMS charge to mobile account.
        MOBILE_PHONE: Payment with mobile device / mobile app. [Use more
            specific MOBILE app]
        MOBILE_APP: Payment with mobile device / mobile app. +v1.2.2
        VOUCHER: Payment with coupons or vouchers.
        TOKEN: Payment with physical tokens.
        WARRANT: Payment with warrant issued by an organisation (e.g.
            Army, government).
        MILEAGE_POINTS: Payment in mileage points.
        OTHER: Other means of payment .
    """

    CASH = "cash"
    CASH_EXACT_CHANGE_ONLY = "cashExactChangeOnly"
    CASH_AND_CARD = "cashAndCard"
    COIN = "coin"
    BANKNOTE = "banknote"
    CHEQUE = "cheque"
    TRAVELLERS_CHEQUE = "travellersCheque"
    POSTAL_ORDER = "postalOrder"
    COMPANY_CHEQUE = "companyCheque"
    CREDIT_CARD = "creditCard"
    DEBIT_CARD = "debitCard"
    CARDS_ONLY = "cardsOnly"
    TRAVEL_CARD = "travelCard"
    CONTACTLESS_PAYMENT_CARD = "contactlessPaymentCard"
    CONTACTLESS_TRAVEL_CARD = "contactlessTravelCard"
    DIRECT_DEBIT = "directDebit"
    BANK_TRANSFER = "bankTransfer"
    EPAY_DEVICE = "epayDevice"
    EPAY_ACCOUNT = "epayAccount"
    SMS = "sms"
    MOBILE_PHONE = "mobilePhone"
    MOBILE_APP = "mobileApp"
    VOUCHER = "voucher"
    TOKEN = "token"
    WARRANT = "warrant"
    MILEAGE_POINTS = "mileagePoints"
    OTHER = "other"

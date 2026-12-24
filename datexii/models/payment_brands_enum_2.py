from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


class PaymentBrandsEnum2(StrEnum):
    AMERICAN_EXPRESS = "americanExpress"
    APPLE_PAY = "applePay"
    CIRRUS = "cirrus"
    DINERS_CLUB = "dinersClub"
    DISCOVER_CARD = "discoverCard"
    GIRO_CARD = "giroCard"
    MAESTRO = "maestro"
    MASTER_CARD = "masterCard"
    VISA = "visa"
    VPAY = "vpay"
    OTHER = "other"
    EXTENDED = "_extended"

from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


class LoadTypeEnumExtensionType(StrEnum):
    DANGEROUS_GOODS = "dangerousGoods"
    MAIL = "mail"
    MEDICAL_SUPPLIES = "medicalSupplies"
    MONEY_AND_VALUABLES = "moneyAndValuables"
    PASSENGER = "passenger"
    PERSON_WITH_DISABILITY = "personWithDisability"

from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class UicRateTypeEnumeration(StrEnum):
    """
    UIC Rate Type UIC 5263Code list.
    """

    NORMAL = "normal"
    DISCOUNT_IN_TRAIN_OTHER_THAN_TGV = "discountInTrainOtherThanTGV"
    SPECIAL_FARE = "specialFare"
    SUPPLEMENT = "supplement"
    NO_PUBLISHED_TARIFF = "noPublishedTariff"

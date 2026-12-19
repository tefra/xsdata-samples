from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.opentravel.org/OTA/2003/05"


@dataclass(kw_only=True)
class CouponOfferType:
    """
    Not used.
    """

    promo_id: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    corp_id: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    headline: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    discount_pctg: object | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )

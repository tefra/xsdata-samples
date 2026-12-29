from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class DeliveryMethodEnumeration(StrEnum):
    """
    Delivery Method: Fetched or Direct Delivery.
    """

    DIRECT = "direct"
    FETCHED = "fetched"

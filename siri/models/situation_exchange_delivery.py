from __future__ import annotations

from dataclasses import dataclass

from siri.models.situation_exchange_delivery_structure import (
    SituationExchangeDeliveryStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationExchangeDelivery(SituationExchangeDeliveryStructure):
    """
    Delivery for Situation Exchange Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

from __future__ import annotations

from dataclasses import dataclass

from siri.models.situation_exchange_delivery_structure import (
    SituationExchangeDeliveryStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class IncludedSituationExchangeDelivery(SituationExchangeDeliveryStructure):
    """
    Delivery of Situation Exchange Service included as supplement to main
    functional service delivery.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

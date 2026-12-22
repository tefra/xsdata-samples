from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.situation_exchange_delivery import SituationExchangeDelivery

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationExchangeDeliveriesStructure:
    """
    Type for Deliveries for Situation Exchange Service.

    Used in WSDL.

    :ivar situation_exchange_delivery: Delivery for Vehicle Activity
        Service.
    """

    situation_exchange_delivery: list[SituationExchangeDelivery] = field(
        default_factory=list,
        metadata={
            "name": "SituationExchangeDelivery",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )

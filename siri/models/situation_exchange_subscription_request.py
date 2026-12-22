from __future__ import annotations

from dataclasses import dataclass

from siri.models.situation_exchange_subscription_structure import (
    SituationExchangeSubscriptionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationExchangeSubscriptionRequest(
    SituationExchangeSubscriptionStructure
):
    """
    Request for a subscription to the Situation Exchange Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

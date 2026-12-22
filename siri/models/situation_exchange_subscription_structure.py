from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_subscription_structure import (
    AbstractSubscriptionStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.situation_exchange_request_1 import SituationExchangeRequest1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationExchangeSubscriptionStructure(AbstractSubscriptionStructure):
    """
    Type for Subscription Request for Situation Exchange Service.

    :ivar situation_exchange_request:
    :ivar incremental_updates: Whether the producer will return the
        complete set of current data, or only provide updates to this
        data, i.e. additions, modifications and deletions. If false or
        omitted, each subscription response will contain the full
        information as specified in this request.
    :ivar extensions:
    """

    situation_exchange_request: SituationExchangeRequest1 = field(
        metadata={
            "name": "SituationExchangeRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    incremental_updates: bool | None = field(
        default=None,
        metadata={
            "name": "IncrementalUpdates",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

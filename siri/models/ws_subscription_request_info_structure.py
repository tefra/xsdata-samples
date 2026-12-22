from __future__ import annotations

from dataclasses import dataclass

from siri.models.abstract_subscription_request_structure import (
    AbstractSubscriptionRequestStructure,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class WsSubscriptionRequestInfoStructure(AbstractSubscriptionRequestStructure):
    pass

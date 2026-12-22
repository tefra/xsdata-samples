from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extensions_structure import ExtensionsStructure
from siri.models.siri_subscription_request_structure import (
    SiriSubscriptionRequestStructure,
)
from siri.models.ws_subscription_request_info_structure import (
    WsSubscriptionRequestInfoStructure,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class SubscriptionRequest2:
    class Meta:
        name = "SubscriptionRequest"
        namespace = "http://wsdl.siri.org.uk"

    subscription_request_info: WsSubscriptionRequestInfoStructure = field(
        metadata={
            "name": "SubscriptionRequestInfo",
            "type": "Element",
            "namespace": "",
        }
    )
    request: SiriSubscriptionRequestStructure = field(
        metadata={
            "name": "Request",
            "type": "Element",
            "namespace": "",
        }
    )
    request_extension: ExtensionsStructure = field(
        metadata={
            "name": "RequestExtension",
            "type": "Element",
            "namespace": "",
        }
    )

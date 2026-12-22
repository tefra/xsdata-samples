from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.extensions_structure import ExtensionsStructure
from siri.models.request_structure import RequestStructure
from siri.models.terminate_subscription_request_body_structure import (
    TerminateSubscriptionRequestBodyStructure,
)

__NAMESPACE__ = "http://wsdl.siri.org.uk"


@dataclass(kw_only=True)
class DeleteSubscriptionRequest:
    class Meta:
        namespace = "http://wsdl.siri.org.uk"

    delete_subscription_info: RequestStructure = field(
        metadata={
            "name": "DeleteSubscriptionInfo",
            "type": "Element",
            "namespace": "",
        }
    )
    request: TerminateSubscriptionRequestBodyStructure = field(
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

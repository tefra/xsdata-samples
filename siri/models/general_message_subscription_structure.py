from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_subscription_structure import (
    AbstractSubscriptionStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.general_message_request_1 import GeneralMessageRequest1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class GeneralMessageSubscriptionStructure(AbstractSubscriptionStructure):
    """
    Subscription for General Message Service.
    """

    general_message_request: GeneralMessageRequest1 = field(
        metadata={
            "name": "GeneralMessageRequest",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

from __future__ import annotations

from dataclasses import dataclass

from siri.models.general_message_subscription_structure import (
    GeneralMessageSubscriptionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class GeneralMessageSubscriptionRequest(GeneralMessageSubscriptionStructure):
    """
    Request for a subscription to General Message Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

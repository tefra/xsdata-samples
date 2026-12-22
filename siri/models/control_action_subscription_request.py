from __future__ import annotations

from dataclasses import dataclass

from siri.models.control_action_subscription_structure import (
    ControlActionSubscriptionStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionSubscriptionRequest(ControlActionSubscriptionStructure):
    """
    Request for a subscription to Control Action Service.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

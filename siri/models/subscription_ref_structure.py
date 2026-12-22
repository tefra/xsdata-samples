from __future__ import annotations

from dataclasses import dataclass

from siri.models.subscription_qualifier_structure import (
    SubscriptionQualifierStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SubscriptionRefStructure(SubscriptionQualifierStructure):
    """
    Type for reference to a subscription.
    """

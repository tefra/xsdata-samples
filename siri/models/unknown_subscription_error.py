from __future__ import annotations

from dataclasses import dataclass

from siri.models.unknown_subscription_error_structure import (
    UnknownSubscriptionErrorStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class UnknownSubscriptionError(UnknownSubscriptionErrorStructure):
    """
    Error: Subscription not found.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

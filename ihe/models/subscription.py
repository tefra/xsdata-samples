from __future__ import annotations

from dataclasses import dataclass

from ihe.models.subscription_type import SubscriptionType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class Subscription(SubscriptionType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"

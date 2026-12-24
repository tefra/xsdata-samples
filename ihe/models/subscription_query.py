from __future__ import annotations

from dataclasses import dataclass

from ihe.models.subscription_query_type import SubscriptionQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class SubscriptionQuery(SubscriptionQueryType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"

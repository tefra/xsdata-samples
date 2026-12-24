from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.adhoc_query_query_type import AdhocQueryQueryType
from ihe.models.registry_object_query_type import RegistryObjectQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class SubscriptionQueryType(RegistryObjectQueryType):
    selector_query: AdhocQueryQueryType | None = field(
        default=None,
        metadata={
            "name": "SelectorQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )

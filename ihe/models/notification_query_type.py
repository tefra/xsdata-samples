from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.registry_object_query_type import (
    RegistryObjectQuery,
    RegistryObjectQueryType,
)

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class NotificationQueryType(RegistryObjectQueryType):
    registry_object_query: RegistryObjectQuery | None = field(
        default=None,
        metadata={
            "name": "RegistryObjectQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )

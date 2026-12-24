from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.registry_object_query_type import (
    ClassificationNodeQueryType,
    RegistryObjectQueryType,
)
from ihe.models.user_query_type import UserQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class AuditableEventQueryType(RegistryObjectQueryType):
    affected_object_query: list[RegistryObjectQueryType] = field(
        default_factory=list,
        metadata={
            "name": "AffectedObjectQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    event_type_query: ClassificationNodeQueryType | None = field(
        default=None,
        metadata={
            "name": "EventTypeQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    user_query: UserQueryType | None = field(
        default=None,
        metadata={
            "name": "UserQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )

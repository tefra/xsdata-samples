from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.organization_query_type import OrganizationQueryType
from ihe.models.registry_object_query_type import RegistryObjectQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class RegistryQueryType(RegistryObjectQueryType):
    operator_query: OrganizationQueryType | None = field(
        default=None,
        metadata={
            "name": "OperatorQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )

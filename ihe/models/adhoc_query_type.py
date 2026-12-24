from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.query_expression import QueryExpression
from ihe.models.registry_object_type import RegistryObjectType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class AdhocQueryType(RegistryObjectType):
    """
    A registry query.

    A QueryExpression child element is not required when invoking a stored
    query.
    """

    query_expression: QueryExpression | None = field(
        default=None,
        metadata={
            "name": "QueryExpression",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )

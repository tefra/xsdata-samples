from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.query_expression_branch_type import QueryExpressionBranchType
from ihe.models.registry_object_query_type import RegistryObjectQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class AdhocQueryQueryType(RegistryObjectQueryType):
    query_expression_branch: QueryExpressionBranchType | None = field(
        default=None,
        metadata={
            "name": "QueryExpressionBranch",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.branch_type import BranchType
from ihe.models.registry_object_query_type import ClassificationNodeQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class QueryExpressionBranchType(BranchType):
    query_language_query: ClassificationNodeQueryType | None = field(
        default=None,
        metadata={
            "name": "QueryLanguageQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )

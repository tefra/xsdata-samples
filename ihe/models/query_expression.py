from __future__ import annotations

from dataclasses import dataclass

from ihe.models.query_expression_type import QueryExpressionType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class QueryExpression(QueryExpressionType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"

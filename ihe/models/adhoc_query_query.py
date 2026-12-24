from __future__ import annotations

from dataclasses import dataclass

from ihe.models.adhoc_query_query_type import AdhocQueryQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class AdhocQueryQuery(AdhocQueryQueryType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"

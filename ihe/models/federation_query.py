from __future__ import annotations

from dataclasses import dataclass

from ihe.models.federation_query_type import FederationQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class FederationQuery(FederationQueryType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"

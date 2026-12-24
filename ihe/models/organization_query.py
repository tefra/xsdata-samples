from __future__ import annotations

from dataclasses import dataclass

from ihe.models.organization_query_type import OrganizationQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class OrganizationQuery(OrganizationQueryType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"

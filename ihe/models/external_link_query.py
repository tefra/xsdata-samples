from __future__ import annotations

from dataclasses import dataclass

from ihe.models.external_link_query_type import ExternalLinkQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class ExternalLinkQuery(ExternalLinkQueryType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"

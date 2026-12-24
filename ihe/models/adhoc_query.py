from __future__ import annotations

from dataclasses import dataclass

from ihe.models.adhoc_query_type import AdhocQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class AdhocQuery(AdhocQueryType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"

from __future__ import annotations

from dataclasses import dataclass

from ihe.models.registry_query_type import RegistryQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class RegistryQuery(RegistryQueryType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"

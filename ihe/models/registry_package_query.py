from __future__ import annotations

from dataclasses import dataclass

from ihe.models.registry_package_query_type import RegistryPackageQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class RegistryPackageQuery(RegistryPackageQueryType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"

from __future__ import annotations

from dataclasses import dataclass

from ihe.models.registry_object_query_type import RegistryObjectQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class RegistryPackageQueryType(RegistryObjectQueryType):
    pass

from __future__ import annotations

from dataclasses import dataclass

from ihe.models.registry_response_type import RegistryResponseType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rs:3.0"


@dataclass(kw_only=True)
class RegistryResponse(RegistryResponseType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rs:3.0"

from __future__ import annotations

from dataclasses import dataclass

from ihe.models.registry_request_type import RegistryRequestType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rs:3.0"


@dataclass(kw_only=True)
class RegistryRequest(RegistryRequestType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rs:3.0"

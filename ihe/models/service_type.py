from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.registry_object_type import RegistryObjectType
from ihe.models.service_binding import ServiceBinding

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class ServiceType(RegistryObjectType):
    service_binding: list[ServiceBinding] = field(
        default_factory=list,
        metadata={
            "name": "ServiceBinding",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )

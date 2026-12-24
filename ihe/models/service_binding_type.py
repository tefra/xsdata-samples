from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.registry_object_type import RegistryObjectType
from ihe.models.specification_link import SpecificationLink

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class ServiceBindingType(RegistryObjectType):
    specification_link: list[SpecificationLink] = field(
        default_factory=list,
        metadata={
            "name": "SpecificationLink",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )
    service: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    access_uri: str | None = field(
        default=None,
        metadata={
            "name": "accessURI",
            "type": "Attribute",
        },
    )
    target_binding: str | None = field(
        default=None,
        metadata={
            "name": "targetBinding",
            "type": "Attribute",
        },
    )

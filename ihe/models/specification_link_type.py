from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.registry_object_type import RegistryObjectType
from ihe.models.usage_description import UsageDescription
from ihe.models.usage_parameter import UsageParameter

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class SpecificationLinkType(RegistryObjectType):
    usage_description: UsageDescription | None = field(
        default=None,
        metadata={
            "name": "UsageDescription",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )
    usage_parameter: list[UsageParameter] = field(
        default_factory=list,
        metadata={
            "name": "UsageParameter",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )
    service_binding: str = field(
        metadata={
            "name": "serviceBinding",
            "type": "Attribute",
        }
    )
    specification_object: str = field(
        metadata={
            "name": "specificationObject",
            "type": "Attribute",
        }
    )

from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.international_string_branch_type import (
    InternationalStringBranchType,
)
from ihe.models.registry_object_query_type import RegistryObjectQueryType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class ServiceQueryType(RegistryObjectQueryType):
    service_binding_query: list[ServiceBindingQuery] = field(
        default_factory=list,
        metadata={
            "name": "ServiceBindingQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )


@dataclass(kw_only=True)
class ServiceQuery(ServiceQueryType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class ServiceBindingQueryType(RegistryObjectQueryType):
    service_query: ServiceQuery | None = field(
        default=None,
        metadata={
            "name": "ServiceQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    specification_link_query: list[SpecificationLinkQuery] = field(
        default_factory=list,
        metadata={
            "name": "SpecificationLinkQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    target_binding_query: ServiceBindingQueryType | None = field(
        default=None,
        metadata={
            "name": "TargetBindingQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )


@dataclass(kw_only=True)
class ServiceBindingQuery(ServiceBindingQueryType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class SpecificationLinkQueryType(RegistryObjectQueryType):
    usage_description_branch: InternationalStringBranchType | None = field(
        default=None,
        metadata={
            "name": "UsageDescriptionBranch",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    service_binding_query: ServiceBindingQuery | None = field(
        default=None,
        metadata={
            "name": "ServiceBindingQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    specification_object_query: RegistryObjectQueryType | None = field(
        default=None,
        metadata={
            "name": "SpecificationObjectQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )


@dataclass(kw_only=True)
class SpecificationLinkQuery(SpecificationLinkQueryType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"

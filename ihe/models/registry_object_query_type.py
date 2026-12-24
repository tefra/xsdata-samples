from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.filter_query_type import FilterQueryType
from ihe.models.filter_type import FilterType
from ihe.models.international_string_branch_type import (
    InternationalStringBranchType,
)
from ihe.models.slot_branch_type import SlotBranchType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class RegistryObjectQueryType(FilterQueryType):
    slot_branch: list[SlotBranchType] = field(
        default_factory=list,
        metadata={
            "name": "SlotBranch",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    name_branch: InternationalStringBranchType | None = field(
        default=None,
        metadata={
            "name": "NameBranch",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    description_branch: InternationalStringBranchType | None = field(
        default=None,
        metadata={
            "name": "DescriptionBranch",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    version_info_filter: FilterType | None = field(
        default=None,
        metadata={
            "name": "VersionInfoFilter",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    classification_query: list[ClassificationQuery] = field(
        default_factory=list,
        metadata={
            "name": "ClassificationQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    external_identifier_query: list[ExternalIdentifierQuery] = field(
        default_factory=list,
        metadata={
            "name": "ExternalIdentifierQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    object_type_query: ClassificationNodeQueryType | None = field(
        default=None,
        metadata={
            "name": "ObjectTypeQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    status_query: ClassificationNodeQueryType | None = field(
        default=None,
        metadata={
            "name": "StatusQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    source_association_query: list[AssociationQueryType] = field(
        default_factory=list,
        metadata={
            "name": "SourceAssociationQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    target_association_query: list[AssociationQueryType] = field(
        default_factory=list,
        metadata={
            "name": "TargetAssociationQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )


@dataclass(kw_only=True)
class ClassificationNodeQueryType(RegistryObjectQueryType):
    parent_query: RegistryObjectQueryType | None = field(
        default=None,
        metadata={
            "name": "ParentQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    children_query: list[ClassificationNodeQueryType] = field(
        default_factory=list,
        metadata={
            "name": "ChildrenQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )


@dataclass(kw_only=True)
class RegistryObjectQuery(RegistryObjectQueryType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class AssociationQueryType(RegistryObjectQueryType):
    association_type_query: ClassificationNodeQueryType | None = field(
        default=None,
        metadata={
            "name": "AssociationTypeQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    source_object_query: RegistryObjectQueryType | None = field(
        default=None,
        metadata={
            "name": "SourceObjectQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    target_object_query: RegistryObjectQueryType | None = field(
        default=None,
        metadata={
            "name": "TargetObjectQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )


@dataclass(kw_only=True)
class ClassificationNodeQuery(ClassificationNodeQueryType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class ClassificationSchemeQueryType(RegistryObjectQueryType):
    children_query: list[ClassificationNodeQueryType] = field(
        default_factory=list,
        metadata={
            "name": "ChildrenQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    node_type_query: ClassificationNodeQueryType | None = field(
        default=None,
        metadata={
            "name": "NodeTypeQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )


@dataclass(kw_only=True)
class ClassificationSchemeQuery(ClassificationSchemeQueryType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class ExternalIdentifierQueryType(RegistryObjectQueryType):
    registry_object_query: RegistryObjectQuery | None = field(
        default=None,
        metadata={
            "name": "RegistryObjectQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    identification_scheme_query: ClassificationSchemeQueryType | None = field(
        default=None,
        metadata={
            "name": "IdentificationSchemeQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )


@dataclass(kw_only=True)
class ClassificationQueryType(RegistryObjectQueryType):
    classification_scheme_query: ClassificationSchemeQuery | None = field(
        default=None,
        metadata={
            "name": "ClassificationSchemeQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    classified_object_query: RegistryObjectQueryType | None = field(
        default=None,
        metadata={
            "name": "ClassifiedObjectQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )
    classification_node_query: ClassificationNodeQuery | None = field(
        default=None,
        metadata={
            "name": "ClassificationNodeQuery",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0",
        },
    )


@dataclass(kw_only=True)
class ExternalIdentifierQuery(ExternalIdentifierQueryType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"


@dataclass(kw_only=True)
class ClassificationQuery(ClassificationQueryType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:query:3.0"

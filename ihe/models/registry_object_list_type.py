from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ihe.models.adhoc_query import AdhocQuery
from ihe.models.association import Association
from ihe.models.auditable_event import AuditableEvent
from ihe.models.classification_node_type import ClassificationNode
from ihe.models.classification_scheme import ClassificationScheme
from ihe.models.external_link import ExternalLink
from ihe.models.extrinsic_object import ExtrinsicObject
from ihe.models.federation import Federation
from ihe.models.identifiable import Identifiable
from ihe.models.object_ref import ObjectRef
from ihe.models.organization import Organization
from ihe.models.person import Person
from ihe.models.registry import Registry
from ihe.models.registry_object import RegistryObject
from ihe.models.registry_object_type import (
    Classification,
    ExternalIdentifier,
    RegistryObjectType,
)
from ihe.models.service import Service
from ihe.models.service_binding import ServiceBinding
from ihe.models.specification_link import SpecificationLink
from ihe.models.subscription import Subscription
from ihe.models.user import User

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class RegistryObjectListType:
    choice: list[
        Subscription
        | Federation
        | Registry
        | User
        | Person
        | SpecificationLink
        | ServiceBinding
        | Service
        | RegistryPackage
        | Organization
        | ExtrinsicObject
        | ExternalLink
        | ExternalIdentifier
        | ClassificationScheme
        | ClassificationNode
        | Classification
        | AuditableEvent
        | Association
        | AdhocQuery
        | RegistryObject
        | ObjectRef
        | Identifiable
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "Subscription",
                    "type": Subscription,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "Federation",
                    "type": Federation,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "Registry",
                    "type": Registry,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "User",
                    "type": User,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "Person",
                    "type": Person,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "SpecificationLink",
                    "type": SpecificationLink,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "ServiceBinding",
                    "type": ServiceBinding,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "Service",
                    "type": Service,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "RegistryPackage",
                    "type": ForwardRef("RegistryPackage"),
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "Organization",
                    "type": Organization,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "ExtrinsicObject",
                    "type": ExtrinsicObject,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "ExternalLink",
                    "type": ExternalLink,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "ExternalIdentifier",
                    "type": ExternalIdentifier,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "ClassificationScheme",
                    "type": ClassificationScheme,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "ClassificationNode",
                    "type": ClassificationNode,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "Classification",
                    "type": Classification,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "AuditableEvent",
                    "type": AuditableEvent,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "Association",
                    "type": Association,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "AdhocQuery",
                    "type": AdhocQuery,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "RegistryObject",
                    "type": RegistryObject,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "ObjectRef",
                    "type": ObjectRef,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
                {
                    "name": "Identifiable",
                    "type": Identifiable,
                    "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
                },
            ),
        },
    )


@dataclass(kw_only=True)
class RegistryObjectList(RegistryObjectListType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class RegistryPackageType(RegistryObjectType):
    """
    RegistryPackage is the mapping of the same named interface in ebRIM.

    It extends RegistryObject. A RegistryPackage is a named collection of
    objects.
    """

    registry_object_list: RegistryObjectList | None = field(
        default=None,
        metadata={
            "name": "RegistryObjectList",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )


@dataclass(kw_only=True)
class RegistryPackage(RegistryPackageType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"

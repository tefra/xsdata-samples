from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.description import Description
from ihe.models.identifiable_type import IdentifiableType
from ihe.models.name import Name
from ihe.models.version_info_type import VersionInfoType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class RegistryObjectType(IdentifiableType):
    name: Name | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )
    description: Description | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )
    version_info: VersionInfoType | None = field(
        default=None,
        metadata={
            "name": "VersionInfo",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )
    classification: list[Classification] = field(
        default_factory=list,
        metadata={
            "name": "Classification",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )
    external_identifier: list[ExternalIdentifier] = field(
        default_factory=list,
        metadata={
            "name": "ExternalIdentifier",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )
    lid: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    object_type: str | None = field(
        default=None,
        metadata={
            "name": "objectType",
            "type": "Attribute",
        },
    )
    status: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ClassificationType(RegistryObjectType):
    """
    Classification is the mapping of the same named interface in ebRIM.

    It extends RegistryObject. A Classification specifies references to two
    registry entrys. The classifiedObject is id of the Object being
    classified. The classificationNode is id of the ClassificationNode
    classying the object.
    """

    classification_scheme: str | None = field(
        default=None,
        metadata={
            "name": "classificationScheme",
            "type": "Attribute",
        },
    )
    classified_object: str = field(
        metadata={
            "name": "classifiedObject",
            "type": "Attribute",
        }
    )
    classification_node: str | None = field(
        default=None,
        metadata={
            "name": "classificationNode",
            "type": "Attribute",
        },
    )
    node_representation: str | None = field(
        default=None,
        metadata={
            "name": "nodeRepresentation",
            "type": "Attribute",
            "max_length": 256,
        },
    )


@dataclass(kw_only=True)
class ExternalIdentifierType(RegistryObjectType):
    """
    ExternalIdentifier is the mapping of the same named interface in ebRIM.

    It extends RegistryObject.
    """

    registry_object: str = field(
        metadata={
            "name": "registryObject",
            "type": "Attribute",
        }
    )
    identification_scheme: str = field(
        metadata={
            "name": "identificationScheme",
            "type": "Attribute",
        }
    )
    value: str = field(
        metadata={
            "type": "Attribute",
            "max_length": 256,
        }
    )


@dataclass(kw_only=True)
class Classification(ClassificationType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class ExternalIdentifier(ExternalIdentifierType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"

from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.registry_object_type import RegistryObjectType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class ClassificationNodeType(RegistryObjectType):
    """
    ClassificationNode is the mapping of the same named interface in ebRIM.

    It extends RegistryObject. ClassificationNode is used to submit a
    Classification tree to the Registry. The parent attribute is the id to
    the parent node. code is an optional code value for a
    ClassificationNode often defined by an external taxonomy (e.g. NAICS).
    """

    classification_node: list[ClassificationNode] = field(
        default_factory=list,
        metadata={
            "name": "ClassificationNode",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )
    parent: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    code: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "max_length": 256,
        },
    )
    path: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )


@dataclass(kw_only=True)
class ClassificationNode(ClassificationNodeType):
    class Meta:
        namespace = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"

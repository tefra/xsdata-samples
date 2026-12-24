from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.classification_node_type import ClassificationNode
from ihe.models.registry_object_type import RegistryObjectType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class ClassificationSchemeType(RegistryObjectType):
    """
    ClassificationScheme is the mapping of the same named interface in
    ebRIM.

    It extends RegistryObject.
    """

    classification_node: list[ClassificationNode] = field(
        default_factory=list,
        metadata={
            "name": "ClassificationNode",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )
    is_internal: bool = field(
        metadata={
            "name": "isInternal",
            "type": "Attribute",
        }
    )
    node_type: str = field(
        metadata={
            "name": "nodeType",
            "type": "Attribute",
        }
    )

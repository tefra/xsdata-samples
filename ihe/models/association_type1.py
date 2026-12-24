from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.registry_object_type import RegistryObjectType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class AssociationType1(RegistryObjectType):
    """
    Association is the mapping of the same named interface in ebRIM.

    It extends RegistryObject. An Association specifies references to two
    previously submitted registry entrys. The sourceObject is id of the
    sourceObject in association The targetObject is id of the targetObject
    in association.
    """

    association_type: str = field(
        metadata={
            "name": "associationType",
            "type": "Attribute",
        }
    )
    source_object: str = field(
        metadata={
            "name": "sourceObject",
            "type": "Attribute",
        }
    )
    target_object: str = field(
        metadata={
            "name": "targetObject",
            "type": "Attribute",
        }
    )

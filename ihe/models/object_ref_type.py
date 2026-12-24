from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.identifiable_type import IdentifiableType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class ObjectRefType(IdentifiableType):
    """
    Use to reference an Object by its id.

    Specifies the id attribute of the object as its id attribute. id
    attribute in ObjectAttributes is exactly the same syntax and semantics
    as id attribute in RegistryObject.
    """

    create_replica: bool = field(
        default=False,
        metadata={
            "name": "createReplica",
            "type": "Attribute",
        },
    )

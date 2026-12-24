from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.slot import Slot

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class IdentifiableType:
    """
    Common base type for all types that have unique identity.

    If id is provided and is not in proper URN syntax then it is used for
    linkage within document and is ignored by the registry. In this case
    the registry generates a UUID URN for id attribute. id must not be null
    when object is retrieved from the registry.
    """

    slot: list[Slot] = field(
        default_factory=list,
        metadata={
            "name": "Slot",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    home: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )

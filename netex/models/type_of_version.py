from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_version_value_structure import TypeOfVersionValueStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfVersion(TypeOfVersionValueStructure):
    """
    DEPRECATED: A classification of the VERSIONs. -v2.0.

    Attributes:
        id: Reference to a TYPE OF VERSION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )

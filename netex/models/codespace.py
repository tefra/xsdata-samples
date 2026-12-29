from __future__ import annotations

from dataclasses import dataclass, field

from .codespace_structure import CodespaceStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Codespace(CodespaceStructure):
    """
    A system for uniquely identifying objects of a given type.

    Used for the distributed management of objects from many different
    sources. For example each region of a country may be given a different
    codespace to use when allocating stop identifiers which will be unique
    within a country.

    Attributes:
        id: Identifier of CODESPACE. May be the same as Xmlns prefix.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )

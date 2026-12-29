from __future__ import annotations

from dataclasses import dataclass

from .type_of_value_version_structure import TypeOfValueVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfVersionValueStructure(TypeOfValueVersionStructure):
    """
    DEPRECATED: Type for a TYPE OF VERSION. -v2.0.
    """

    class Meta:
        name = "TypeOfVersion_ValueStructure"

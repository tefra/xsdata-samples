from __future__ import annotations

from dataclasses import dataclass

from .type_of_value_version_structure import TypeOfValueVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfDriverPermitValueStructure(TypeOfValueVersionStructure):
    """
    Type for a TYPE OF DRIVER PERMIT.
    """

    class Meta:
        name = "TypeOfDriverPermit_ValueStructure"

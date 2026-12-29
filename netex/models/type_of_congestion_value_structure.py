from __future__ import annotations

from dataclasses import dataclass

from .type_of_entity_version_structure import TypeOfEntityVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfCongestionValueStructure(TypeOfEntityVersionStructure):
    """
    Type for a TYPE OF CONGESTION.
    """

    class Meta:
        name = "TypeOfCongestion_ValueStructure"

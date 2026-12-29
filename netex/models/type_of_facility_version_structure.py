from __future__ import annotations

from dataclasses import dataclass

from .type_of_entity_version_structure import TypeOfEntityVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfFacilityVersionStructure(TypeOfEntityVersionStructure):
    """
    Type for TYPE OF FACILITY.
    """

    class Meta:
        name = "TypeOfFacility_VersionStructure"

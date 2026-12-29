from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_organisational_unit_ref_structure_type import (
    NameOfClassOrganisationalUnitRefStructureType,
)
from .organisation_part_ref_structure import OrganisationPartRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OrganisationalUnitRefStructure(OrganisationPartRefStructure):
    """
    Type for Reference to a ORGANISATIONAL UNIT.

    Attributes:
        name_of_ref_class: Automatic reference class for
            OrganisationalUnitRefStructure
    """

    name_of_ref_class: NameOfClassOrganisationalUnitRefStructureType = field(
        default=NameOfClassOrganisationalUnitRefStructureType.ORGANISATIONAL_UNIT,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )

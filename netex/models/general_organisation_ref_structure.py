from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_general_organisation_ref_structure_type import (
    NameOfClassGeneralOrganisationRefStructureType,
)
from .other_organisation_ref_structure import OtherOrganisationRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GeneralOrganisationRefStructure(OtherOrganisationRefStructure):
    """
    Type for a reference to a GENERAL ORGANISATION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            GeneralOrganisationRefStructure
    """

    name_of_ref_class: NameOfClassGeneralOrganisationRefStructureType = field(
        default=NameOfClassGeneralOrganisationRefStructureType.GENERAL_ORGANISATION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )

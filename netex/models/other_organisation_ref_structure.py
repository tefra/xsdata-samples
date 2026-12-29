from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_other_organisation_ref_structure_type import (
    NameOfClassOtherOrganisationRefStructureType,
)
from .organisation_ref_structure import OrganisationRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OtherOrganisationRefStructure(OrganisationRefStructure):
    """
    Type for a reference to an OTHER ORGANISATION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            OtherOrganisationRefStructure
    """

    name_of_ref_class: NameOfClassOtherOrganisationRefStructureType = field(
        default=NameOfClassOtherOrganisationRefStructureType.OTHER_ORGANISATION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )

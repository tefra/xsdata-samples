from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_serviced_organisation_ref_structure_type import (
    NameOfClassServicedOrganisationRefStructureType,
)
from .other_organisation_ref_structure import OtherOrganisationRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServicedOrganisationRefStructure(OtherOrganisationRefStructure):
    """
    Type for a reference to a SERVICED ORGANISATION.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ServicedOrganisationRefStructure
    """

    name_of_ref_class: NameOfClassServicedOrganisationRefStructureType = field(
        default=NameOfClassServicedOrganisationRefStructureType.SERVICED_ORGANISATION,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_control_centre_ref_structure_type import (
    NameOfClassControlCentreRefStructureType,
)
from .organisation_part_ref_structure import OrganisationPartRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ControlCentreRefStructure(OrganisationPartRefStructure):
    """
    Type for a reference to a CONTROL CENTRE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ControlCentreRefStructure
    """

    name_of_ref_class: NameOfClassControlCentreRefStructureType = field(
        default=NameOfClassControlCentreRefStructureType.CONTROL_CENTRE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_onboard_stay_ref_structure_type import (
    NameOfClassOnboardStayRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OnboardStayRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a ONBOARD STAY.

    Attributes:
        name_of_ref_class: Automatic reference class for
            OnboardStayRefStructure
    """

    name_of_ref_class: NameOfClassOnboardStayRefStructureType = field(
        default=NameOfClassOnboardStayRefStructureType.ONBOARD_STAY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )

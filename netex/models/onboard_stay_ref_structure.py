from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_onboard_stay_ref_structure_type import (
    NameOfClassOnboardStayRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OnboardStayRefStructure(VersionOfObjectRefStructure):
    name_of_ref_class: NameOfClassOnboardStayRefStructureType = field(
        default=NameOfClassOnboardStayRefStructureType.ONBOARD_STAY,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )

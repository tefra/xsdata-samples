from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_medium_application_instance_ref_structure_type import (
    NameOfClassMediumApplicationInstanceRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MediumApplicationInstanceRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a MEDIUM APPLICATION INSTANCE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            MediumApplicationInstanceRefStructure
    """

    name_of_ref_class: NameOfClassMediumApplicationInstanceRefStructureType = field(
        default=NameOfClassMediumApplicationInstanceRefStructureType.MEDIUM_APPLICATION_INSTANCE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )

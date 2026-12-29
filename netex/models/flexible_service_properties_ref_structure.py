from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_flexible_service_properties_ref_structure_type import (
    NameOfClassFlexibleServicePropertiesRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FlexibleServicePropertiesRefStructure(VersionOfObjectRefStructure):
    """
    Type for a reference to a FLEXIBLE SERVICE PROPERTIES.

    Attributes:
        name_of_ref_class: Automatic reference class for
            FlexibleServicePropertiesRefStructure
    """

    name_of_ref_class: NameOfClassFlexibleServicePropertiesRefStructureType = field(
        default=NameOfClassFlexibleServicePropertiesRefStructureType.FLEXIBLE_SERVICE_PROPERTIES,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )

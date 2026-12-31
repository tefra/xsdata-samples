from __future__ import annotations

from dataclasses import dataclass, field

from .general_group_of_entities_ref_structure import (
    GeneralGroupOfEntitiesRefStructure,
)
from .name_of_class_general_group_of_entities_ref_structure_type import (
    NameOfClassGeneralGroupOfEntitiesRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DistributionChannelGroupDistributionGroupRef(
    GeneralGroupOfEntitiesRefStructure
):
    """
    Attributes:
        name_of_ref_class: Name of Class of the referenced entity.
            Allows reflection. Fixed for each entity type.
    """

    class Meta:
        global_type = False

    name_of_ref_class: (
        NameOfClassGeneralGroupOfEntitiesRefStructureType | None
    ) = field(
        default=None,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )

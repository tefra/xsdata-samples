from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_entities_ref_structure import GroupOfEntitiesRefStructure
from .name_of_class_group_of_distribution_channels_ref_structure_type import (
    NameOfClassGroupOfDistributionChannelsRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfDistributionChannelsRefStructure(GroupOfEntitiesRefStructure):
    """
    Type for Reference to a GROUP OF DISTRIBUTION CHANNELs.

    Attributes:
        name_of_ref_class: Automatic reference class for
            GroupOfDistributionChannelsRefStructure
    """

    name_of_ref_class: NameOfClassGroupOfDistributionChannelsRefStructureType = field(
        default=NameOfClassGroupOfDistributionChannelsRefStructureType.GROUP_OF_DISTRIBUTION_CHANNELS,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from .mobility_service_ref_structure import MobilityServiceRefStructure
from .name_of_class_online_service_ref_structure_type import (
    NameOfClassOnlineServiceRefStructureType,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OnlineServiceRefStructure(MobilityServiceRefStructure):
    """
    Type for a reference to an ONLINE SERVICE.

    Attributes:
        name_of_ref_class: Automatic reference class for
            OnlineServiceRefStructure
    """

    name_of_ref_class: NameOfClassOnlineServiceRefStructureType = field(
        default=NameOfClassOnlineServiceRefStructureType.ONLINE_SERVICE,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )

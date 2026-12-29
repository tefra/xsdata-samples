from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_dead_run_ref_structure_type import (
    NameOfClassDeadRunRefStructureType,
)
from .vehicle_journey_ref_structure import VehicleJourneyRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DeadRunRefStructure(VehicleJourneyRefStructure):
    """
    Type for a reference to a DEAD RUN.

    Attributes:
        name_of_ref_class: Automatic reference class for
            DeadRunRefStructure
    """

    name_of_ref_class: NameOfClassDeadRunRefStructureType = field(
        default=NameOfClassDeadRunRefStructureType.DEAD_RUN,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )

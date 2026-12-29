from __future__ import annotations

from dataclasses import dataclass, field

from .entity_in_version_structure import DataManagedObjectStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TrainElementTypeDummy(DataManagedObjectStructure):
    """
    Dummy Type for Train Element substitution.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        name = "TrainElementType_Dummy"
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )

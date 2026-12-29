from __future__ import annotations

from dataclasses import dataclass, field

from .entity_in_version_structure import DataManagedObjectStructure
from .multilingual_string import MultilingualString

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleRequirementVersionStructure(DataManagedObjectStructure):
    """
    Type for a VEHICLE REQUIREMENT.

    Attributes:
        name: Name of FACILITY REQUIREMENT.
    """

    class Meta:
        name = "VehicleRequirement_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

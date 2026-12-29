from __future__ import annotations

from dataclasses import dataclass, field

from .path_instructions_rel_structure import PathInstructionsRelStructure
from .point_version_structure import PointVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GenericPathJunctionVersionStructure(PointVersionStructure):
    """
    Type for a GENERIC PATH JUNCTION.

    Attributes:
        path_instructions: Instructions for following PATH LINK. +v2.0
    """

    class Meta:
        name = "GenericPathJunction_VersionStructure"

    path_instructions: PathInstructionsRelStructure | None = field(
        default=None,
        metadata={
            "name": "pathInstructions",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

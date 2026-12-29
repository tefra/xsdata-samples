from __future__ import annotations

from dataclasses import dataclass, field

from .link_version_structure import LinkVersionStructure
from .path_instructions_rel_structure import PathInstructionsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GenericPathLinkVersionStructure(LinkVersionStructure):
    """
    Type for a GENERIC PATH LINK.

    Attributes:
        path_instructions: Instructions for following PATH LINK. +v2.0
    """

    class Meta:
        name = "GenericPathLink_VersionStructure"

    path_instructions: PathInstructionsRelStructure | None = field(
        default=None,
        metadata={
            "name": "pathInstructions",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

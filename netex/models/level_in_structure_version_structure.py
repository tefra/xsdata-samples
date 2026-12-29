from __future__ import annotations

from dataclasses import dataclass, field

from .entity_in_version_structure import VersionedChildStructure
from .level_ref import LevelRef
from .multilingual_string import MultilingualString

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LevelInStructureVersionStructure(VersionedChildStructure):
    """
    Type for LEVEL IN STRUCTURE.

    Attributes:
        floor_label: Label associated with LEVEL within SITE STRUCTURE.
        name: Name of Level in SITE STRUCTURE.
        level_ref:
        order: Order of LEVEL IN STRUCTURE within SITE STRUCTURE. -v2.0
    """

    class Meta:
        name = "LevelInStructure_VersionStructure"

    floor_label: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "FloorLabel",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    level_ref: LevelRef = field(
        metadata={
            "name": "LevelRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )

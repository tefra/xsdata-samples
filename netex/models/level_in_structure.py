from __future__ import annotations

from dataclasses import dataclass

from .level_in_structure_version_structure import (
    LevelInStructureVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class LevelInStructure(LevelInStructureVersionStructure):
    """
    A LEVEL that is accessible in a SITE STRUCTURE with its relative
    lateral order in that SITE STRUCTURE counted from the bottom and
    upwards. +v2.0.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

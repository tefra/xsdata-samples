from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_zone_in_series_ref_structure_type import (
    NameOfClassZoneInSeriesRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ZoneInSeriesRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a ZONE IN SERIES.

    Attributes:
        name_of_ref_class: Automatic reference class for
            ZoneInSeriesRefStructure
    """

    name_of_ref_class: NameOfClassZoneInSeriesRefStructureType = field(
        default=NameOfClassZoneInSeriesRefStructureType.ZONE_IN_SERIES,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )

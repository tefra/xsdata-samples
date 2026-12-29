from __future__ import annotations

from dataclasses import dataclass, field

from .entity_in_version_structure import DataManagedObjectStructure
from .multilingual_string import MultilingualString
from .schematic_map_members_rel_structure import (
    SchematicMapMembersRelStructure,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SchematicMapVersionStructure(DataManagedObjectStructure):
    """
    Type for a SCHEMATIC MAP.

    Attributes:
        name: Name of SCHEMATIC MAP.
        short_name: Short Name.
        image_uri: image for map.
        depicted_object_ref: Parent Entity for map that is depicted by
            it , e.g. a Station, Site,o, Line or Line group.
        members: Elements found in SCHEMATIC MAP.
    """

    class Meta:
        name = "SchematicMap_VersionStructure"

    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    short_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ShortName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    image_uri: str | None = field(
        default=None,
        metadata={
            "name": "ImageUri",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    depicted_object_ref: VersionOfObjectRefStructure | None = field(
        default=None,
        metadata={
            "name": "DepictedObjectRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    members: SchematicMapMembersRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

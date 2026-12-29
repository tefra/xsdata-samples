from __future__ import annotations

from dataclasses import dataclass, field

from .alternative_name_versioned_child_structure import (
    AlternativeNameVersionedChildStructure,
)
from .multilingual_string import MultilingualString

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class AlternativeQuayDescriptorVersionedChildStructure(
    AlternativeNameVersionedChildStructure
):
    """
    Type for a STOP PLACE COMPONENT.

    Attributes:
        cross_road: Name of a Road that crosses the Road the street near
            the SITE ELEMENT that can be used to describe its relative
            location.
        landmark: Name of a Landmark near the SITE ELEMENT that can be
            used to describe its relative location.
    """

    class Meta:
        name = "AlternativeQuayDescriptor_VersionedChildStructure"

    cross_road: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "CrossRoad",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    landmark: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Landmark",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

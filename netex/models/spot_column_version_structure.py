from __future__ import annotations

from dataclasses import dataclass, field

from .entity_in_version_structure import VersionedChildStructure
from .multilingual_string import MultilingualString

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotColumnVersionStructure(VersionedChildStructure):
    """
    Type for a SPOT COLUMN.

    Attributes:
        label: Label of SPOT COLUMN.
        numbering_from_left: Whether number of Columns starts from left
            of vehicle, facing forward, or right. Default is true.
    """

    class Meta:
        name = "SpotColumn_VersionStructure"

    label: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Label",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    numbering_from_left: bool | None = field(
        default=None,
        metadata={
            "name": "NumberingFromLeft",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from .entity_in_version_structure import VersionedChildStructure
from .multilingual_string import MultilingualString

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SpotRowVersionStructure(VersionedChildStructure):
    """
    Type for a SPOT ROW.

    Attributes:
        label: Name of SPOT ROW.
        numbering_from_front: Whether number of ROW starts at front.
            Default is true.
    """

    class Meta:
        name = "SpotRow_VersionStructure"

    label: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Label",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    numbering_from_front: bool | None = field(
        default=None,
        metadata={
            "name": "NumberingFromFront",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )

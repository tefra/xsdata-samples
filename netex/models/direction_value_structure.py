from __future__ import annotations

from dataclasses import dataclass, field

from .direction_ref_structure import DirectionRefStructure
from .direction_type import DirectionType
from .external_object_ref_structure import ExternalObjectRefStructure
from .type_of_value_version_structure import TypeOfValueVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DirectionValueStructure(TypeOfValueVersionStructure):
    """
    Type for DIRECTION.

    Attributes:
        external_direction_ref: An alternative code that uniquely
            identifies the DIRECTION specifically for use in AVMS
            systems. For VDV compatibility. DEPRECATED - use
            privateCodes. -v2.0
        direction_type:
        opposite_direction_ref: Opposite Direction to this direction.
    """

    class Meta:
        name = "Direction_ValueStructure"

    external_direction_ref: ExternalObjectRefStructure | None = field(
        default=None,
        metadata={
            "name": "ExternalDirectionRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    direction_type: DirectionType | None = field(
        default=None,
        metadata={
            "name": "DirectionType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    opposite_direction_ref: DirectionRefStructure | None = field(
        default=None,
        metadata={
            "name": "OppositeDirectionRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

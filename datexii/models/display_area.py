from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.display_geometry import DisplayGeometry
from datexii.models.extension_type import ExtensionType
from datexii.models.lane import Lane
from datexii.models.position_xabsolute_enum_2 import PositionXAbsoluteEnum2
from datexii.models.position_xrelative_enum_2 import PositionXRelativeEnum2
from datexii.models.position_yabsolute_enum_2 import PositionYAbsoluteEnum2
from datexii.models.position_yrelative_enum_2 import PositionYRelativeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class DisplayArea:
    sequencing_capable: bool | None = field(
        default=None,
        metadata={
            "name": "sequencingCapable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    max_number_of_sequential_pages: int | None = field(
        default=None,
        metadata={
            "name": "maxNumberOfSequentialPages",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    position_xabsolute: PositionXAbsoluteEnum2 | None = field(
        default=None,
        metadata={
            "name": "positionXAbsolute",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    position_xrelative_to_previous: PositionXRelativeEnum2 | None = field(
        default=None,
        metadata={
            "name": "positionXRelativeToPrevious",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    position_yabsolute: PositionYAbsoluteEnum2 | None = field(
        default=None,
        metadata={
            "name": "positionYAbsolute",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    position_yrelative_to_previous: PositionYRelativeEnum2 | None = field(
        default=None,
        metadata={
            "name": "positionYRelativeToPrevious",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    display_geometry: DisplayGeometry | None = field(
        default=None,
        metadata={
            "name": "displayGeometry",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    overridden_lane_association: list[Lane] = field(
        default_factory=list,
        metadata={
            "name": "overriddenLaneAssociation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    display_area_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_displayAreaExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )

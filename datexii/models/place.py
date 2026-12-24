from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.common_components import CommonComponents
from datexii.models.extension_type import ExtensionType
from datexii.models.hierarchy_element_general import HierarchyElementGeneral
from datexii.models.layout_enum_2 import LayoutEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class Place(HierarchyElementGeneral):
    layout: LayoutEnum2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    available_floors: str | None = field(
        default=None,
        metadata={
            "name": "availableFloors",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
            "max_length": 1024,
        },
    )
    common_components: CommonComponents | None = field(
        default=None,
        metadata={
            "name": "commonComponents",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    place_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_placeExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )

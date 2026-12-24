from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.additional_characteristics import AdditionalCharacteristics
from datexii.models.dimension_1 import Dimension1
from datexii.models.extension_type import ExtensionType
from datexii.models.hierarchy_element_general import HierarchyElementGeneral
from datexii.models.operating_pattern import OperatingPattern

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class Space(HierarchyElementGeneral):
    space_maximum_usable_dimensions: Dimension1 | None = field(
        default=None,
        metadata={
            "name": "spaceMaximumUsableDimensions",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    operating_pattern: list[OperatingPattern] = field(
        default_factory=list,
        metadata={
            "name": "operatingPattern",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    additional_characteristics: AdditionalCharacteristics | None = field(
        default=None,
        metadata={
            "name": "additionalCharacteristics",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    space_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_spaceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )

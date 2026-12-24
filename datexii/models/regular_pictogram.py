from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.displayed_numerical_information import (
    DisplayedNumericalInformation,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.pictogram import Pictogram
from datexii.models.pictogram_enum_2 import PictogramEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class RegularPictogram(Pictogram):
    pictogram_description: list[PictogramEnum2] = field(
        default_factory=list,
        metadata={
            "name": "pictogramDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    presence_of_red_triangle: bool | None = field(
        default=None,
        metadata={
            "name": "presenceOfRedTriangle",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    displayed_numerical_information: list[DisplayedNumericalInformation] = (
        field(
            default_factory=list,
            metadata={
                "name": "displayedNumericalInformation",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/vms",
                "max_occurs": 2,
            },
        )
    )
    regular_pictogram_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_regularPictogramExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class RgbColour:
    red: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    green: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    blue: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    colour_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "colourName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    rgb_colour_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_rgbColourExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )

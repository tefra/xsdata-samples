from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.display_area import DisplayArea
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class TextDisplayArea(DisplayArea):
    proportional_font: bool | None = field(
        default=None,
        metadata={
            "name": "proportionalFont",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    max_number_of_characters: int | None = field(
        default=None,
        metadata={
            "name": "maxNumberOfCharacters",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    max_number_of_rows: int | None = field(
        default=None,
        metadata={
            "name": "maxNumberOfRows",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    text_code_list_identifier: str | None = field(
        default=None,
        metadata={
            "name": "textCodeListIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
            "max_length": 1024,
        },
    )
    max_font_height: int | None = field(
        default=None,
        metadata={
            "name": "maxFontHeight",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    min_font_height: int | None = field(
        default=None,
        metadata={
            "name": "minFontHeight",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    max_font_width: int | None = field(
        default=None,
        metadata={
            "name": "maxFontWidth",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    min_font_width: int | None = field(
        default=None,
        metadata={
            "name": "minFontWidth",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    max_font_spacing: int | None = field(
        default=None,
        metadata={
            "name": "maxFontSpacing",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    min_font_spacing: int | None = field(
        default=None,
        metadata={
            "name": "minFontSpacing",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    text_display_area_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_textDisplayAreaExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )

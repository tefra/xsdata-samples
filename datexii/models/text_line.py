from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.colour_enum_2 import ColourEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.information_type_enum_2 import InformationTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class TextLine:
    text_line: str = field(
        metadata={
            "name": "textLine",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
            "max_length": 1024,
        }
    )
    line_colour: ColourEnum2 | None = field(
        default=None,
        metadata={
            "name": "lineColour",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    line_flashing: bool | None = field(
        default=None,
        metadata={
            "name": "lineFlashing",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    line_html: str | None = field(
        default=None,
        metadata={
            "name": "lineHtml",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
            "max_length": 1024,
        },
    )
    is_exact_text_on_sign: bool | None = field(
        default=None,
        metadata={
            "name": "isExactTextOnSign",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    text_information_type: list[InformationTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "textInformationType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    text_line_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_textLineExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    line_language: str | None = field(
        default=None,
        metadata={
            "name": "lineLanguage",
            "type": "Attribute",
        },
    )

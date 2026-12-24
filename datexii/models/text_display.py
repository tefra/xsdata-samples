from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.display_area_settings import DisplayAreaSettings
from datexii.models.extension_type import ExtensionType
from datexii.models.text_display_line_index_text_line import (
    TextDisplayLineIndexTextLine,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class TextDisplay(DisplayAreaSettings):
    text_code: str | None = field(
        default=None,
        metadata={
            "name": "textCode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
            "max_length": 1024,
        },
    )
    text_image_url: str | None = field(
        default=None,
        metadata={
            "name": "textImageUrl",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    text_line: list[TextDisplayLineIndexTextLine] = field(
        default_factory=list,
        metadata={
            "name": "textLine",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    text_display_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_textDisplayExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )

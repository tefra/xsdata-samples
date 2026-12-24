from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.supplementary_information_display import (
    SupplementaryInformationDisplay,
)
from datexii.models.text_line import TextLine

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class SupplementaryText(SupplementaryInformationDisplay):
    text_line: TextLine = field(
        metadata={
            "name": "textLine",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        }
    )
    supplementary_text_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_supplementaryTextExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )

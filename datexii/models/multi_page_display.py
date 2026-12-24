from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.display_area_settings import DisplayAreaSettings
from datexii.models.extension_type import ExtensionType
from datexii.models.multi_page_display_page_number_display_area_settings import (
    MultiPageDisplayPageNumberDisplayAreaSettings,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class MultiPageDisplay(DisplayAreaSettings):
    sequence_group_number: int | None = field(
        default=None,
        metadata={
            "name": "sequenceGroupNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    display_area_settings: list[
        MultiPageDisplayPageNumberDisplayAreaSettings
    ] = field(
        default_factory=list,
        metadata={
            "name": "displayAreaSettings",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    multi_page_display_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_multiPageDisplayExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )

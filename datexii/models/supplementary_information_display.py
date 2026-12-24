from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.display_area_settings import DisplayAreaSettings
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class SupplementaryInformationDisplay(DisplayAreaSettings):
    supplementary_information_display_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_supplementaryInformationDisplayExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )

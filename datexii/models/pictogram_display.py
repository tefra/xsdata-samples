from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.display_area_settings import DisplayAreaSettings
from datexii.models.extension_type import ExtensionType
from datexii.models.image_3 import Image3
from datexii.models.pictogram import Pictogram
from datexii.models.supplementary_information_display import (
    SupplementaryInformationDisplay,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class PictogramDisplay(DisplayAreaSettings):
    is_primary_pictogram: bool | None = field(
        default=None,
        metadata={
            "name": "isPrimaryPictogram",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    pictogram_display_url: str | None = field(
        default=None,
        metadata={
            "name": "pictogramDisplayUrl",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    pictogram: Pictogram = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        }
    )
    supplementary_information_display: (
        SupplementaryInformationDisplay | None
    ) = field(
        default=None,
        metadata={
            "name": "supplementaryInformationDisplay",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    image: Image3 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    pictogram_display_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_pictogramDisplayExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )

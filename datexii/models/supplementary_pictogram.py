from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.information_type_enum_2 import InformationTypeEnum2
from datexii.models.multilingual_string import MultilingualString
from datexii.models.supplemental_pictogram_enum_2 import (
    SupplementalPictogramEnum2,
)
from datexii.models.supplementary_information_display import (
    SupplementaryInformationDisplay,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class SupplementaryPictogram(SupplementaryInformationDisplay):
    pictogram_description: SupplementalPictogramEnum2 | None = field(
        default=None,
        metadata={
            "name": "pictogramDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    pictogram_code: str | None = field(
        default=None,
        metadata={
            "name": "pictogramCode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
            "max_length": 1024,
        },
    )
    pictogram_url: str | None = field(
        default=None,
        metadata={
            "name": "pictogramUrl",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    additional_description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "additionalDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    pictogram_flashing: bool | None = field(
        default=None,
        metadata={
            "name": "pictogramFlashing",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    pictogram_information_type: InformationTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "pictogramInformationType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    supplementary_pictogram_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_supplementaryPictogramExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )

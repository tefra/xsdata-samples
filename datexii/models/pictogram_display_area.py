from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.display_area import DisplayArea
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class PictogramDisplayArea(DisplayArea):
    pictogram_code_list_identifier: str | None = field(
        default=None,
        metadata={
            "name": "pictogramCodeListIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
            "max_length": 1024,
        },
    )
    pictogram_number_of_colours: int | None = field(
        default=None,
        metadata={
            "name": "pictogramNumberOfColours",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    pictogram_display_area_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_pictogramDisplayAreaExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.display_area import DisplayArea
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class SupplementaryPanelArea(DisplayArea):
    supplementary_pictogram_code_list_identifier: str | None = field(
        default=None,
        metadata={
            "name": "supplementaryPictogramCodeListIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
            "max_length": 1024,
        },
    )
    related_pictogram_area: int | None = field(
        default=None,
        metadata={
            "name": "relatedPictogramArea",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    supplementary_panel_area_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_supplementaryPanelAreaExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )

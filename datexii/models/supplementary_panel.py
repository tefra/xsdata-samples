from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.road_sign import RoadSign

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class SupplementaryPanel(RoadSign):
    supplementary_panel_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_supplementaryPanelExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )

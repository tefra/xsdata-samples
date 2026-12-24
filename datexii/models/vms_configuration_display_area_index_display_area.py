from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.display_area import DisplayArea

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class VmsConfigurationDisplayAreaIndexDisplayArea:
    class Meta:
        name = "_VmsConfigurationDisplayAreaIndexDisplayArea"

    display_area: DisplayArea = field(
        metadata={
            "name": "displayArea",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        }
    )
    display_area_index: int = field(
        metadata={
            "name": "displayAreaIndex",
            "type": "Attribute",
        }
    )

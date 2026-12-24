from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.display_area_settings import DisplayAreaSettings

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class VmsMessageDisplayAreaIndexDisplayAreaSettings:
    class Meta:
        name = "_VmsMessageDisplayAreaIndexDisplayAreaSettings"

    display_area_settings: DisplayAreaSettings = field(
        metadata={
            "name": "displayAreaSettings",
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

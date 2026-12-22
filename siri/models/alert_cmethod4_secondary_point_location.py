from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.alert_clocation import AlertClocation
from siri.models.extension_type import ExtensionType
from siri.models.offset_distance import OffsetDistance

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class AlertCmethod4SecondaryPointLocation:
    class Meta:
        name = "AlertCMethod4SecondaryPointLocation"

    alert_clocation: AlertClocation = field(
        metadata={
            "name": "alertCLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    offset_distance: OffsetDistance = field(
        metadata={
            "name": "offsetDistance",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    alert_cmethod4_secondary_point_location_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "alertCMethod4SecondaryPointLocationExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            },
        )
    )

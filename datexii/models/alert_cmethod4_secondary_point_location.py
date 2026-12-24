from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.alert_clocation import AlertCLocation
from datexii.models.extension_type import ExtensionType
from datexii.models.offset_distance import OffsetDistance

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class AlertCMethod4SecondaryPointLocation:
    alert_clocation: AlertCLocation = field(
        metadata={
            "name": "alertCLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    offset_distance: OffsetDistance = field(
        metadata={
            "name": "offsetDistance",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    alert_cmethod4_secondary_point_location_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_alertCMethod4SecondaryPointLocationExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/locationReferencing",
            },
        )
    )

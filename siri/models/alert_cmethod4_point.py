from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.alert_cdirection import AlertCdirection
from siri.models.alert_cmethod4_primary_point_location import (
    AlertCmethod4PrimaryPointLocation,
)
from siri.models.alert_cpoint import AlertCpoint
from siri.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class AlertCmethod4Point(AlertCpoint):
    class Meta:
        name = "AlertCMethod4Point"

    alert_cdirection: AlertCdirection = field(
        metadata={
            "name": "alertCDirection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    alert_cmethod4_primary_point_location: AlertCmethod4PrimaryPointLocation = field(
        metadata={
            "name": "alertCMethod4PrimaryPointLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    alert_cmethod4_point_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "alertCMethod4PointExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )

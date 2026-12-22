from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.alert_cdirection import AlertCdirection
from siri.models.alert_cmethod2_primary_point_location import (
    AlertCmethod2PrimaryPointLocation,
)
from siri.models.alert_cpoint import AlertCpoint
from siri.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class AlertCmethod2Point(AlertCpoint):
    class Meta:
        name = "AlertCMethod2Point"

    alert_cdirection: AlertCdirection = field(
        metadata={
            "name": "alertCDirection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    alert_cmethod2_primary_point_location: AlertCmethod2PrimaryPointLocation = field(
        metadata={
            "name": "alertCMethod2PrimaryPointLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    alert_cmethod2_point_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "alertCMethod2PointExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )

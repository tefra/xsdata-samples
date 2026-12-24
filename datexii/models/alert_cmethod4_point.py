from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.alert_cdirection import AlertCDirection
from datexii.models.alert_cmethod4_primary_point_location import (
    AlertCMethod4PrimaryPointLocation,
)
from datexii.models.alert_cpoint import AlertCPoint
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class AlertCMethod4Point(AlertCPoint):
    alert_cdirection: AlertCDirection = field(
        metadata={
            "name": "alertCDirection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    alert_cmethod4_primary_point_location: AlertCMethod4PrimaryPointLocation = field(
        metadata={
            "name": "alertCMethod4PrimaryPointLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    alert_cmethod4_point_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_alertCMethod4PointExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )

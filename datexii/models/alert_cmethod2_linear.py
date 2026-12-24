from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.alert_cdirection import AlertCDirection
from datexii.models.alert_clinear import AlertCLinear
from datexii.models.alert_cmethod2_primary_point_location import (
    AlertCMethod2PrimaryPointLocation,
)
from datexii.models.alert_cmethod2_secondary_point_location import (
    AlertCMethod2SecondaryPointLocation,
)
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class AlertCMethod2Linear(AlertCLinear):
    alert_cdirection: AlertCDirection = field(
        metadata={
            "name": "alertCDirection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    alert_cmethod2_primary_point_location: AlertCMethod2PrimaryPointLocation = field(
        metadata={
            "name": "alertCMethod2PrimaryPointLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    alert_cmethod2_secondary_point_location: AlertCMethod2SecondaryPointLocation = field(
        metadata={
            "name": "alertCMethod2SecondaryPointLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    alert_cmethod2_linear_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_alertCMethod2LinearExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )

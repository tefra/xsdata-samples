from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.alert_cdirection import AlertCDirection
from datexii.models.alert_clinear import AlertCLinear
from datexii.models.alert_cmethod4_primary_point_location import (
    AlertCMethod4PrimaryPointLocation,
)
from datexii.models.alert_cmethod4_secondary_point_location import (
    AlertCMethod4SecondaryPointLocation,
)
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class AlertCMethod4Linear(AlertCLinear):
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
    alert_cmethod4_secondary_point_location: AlertCMethod4SecondaryPointLocation = field(
        metadata={
            "name": "alertCMethod4SecondaryPointLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    alert_cmethod4_linear_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_alertCMethod4LinearExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )

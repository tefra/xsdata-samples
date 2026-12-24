from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.alert_cdirection import AlertCDirection
from datexii.models.alert_clinear import AlertCLinear
from datexii.models.alert_clocation import AlertCLocation
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class AlertCLinearByCode(AlertCLinear):
    alert_cdirection: AlertCDirection = field(
        metadata={
            "name": "alertCDirection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    location_code_for_linear_location: AlertCLocation = field(
        metadata={
            "name": "locationCodeForLinearLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    alert_clinear_by_code_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_alertCLinearByCodeExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )

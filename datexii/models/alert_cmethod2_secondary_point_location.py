from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.alert_clocation import AlertCLocation
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class AlertCMethod2SecondaryPointLocation:
    alert_clocation: AlertCLocation = field(
        metadata={
            "name": "alertCLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    alert_cmethod2_secondary_point_location_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_alertCMethod2SecondaryPointLocationExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/locationReferencing",
            },
        )
    )

from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.alert_clocation import AlertClocation
from siri.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class AlertCmethod2SecondaryPointLocation:
    class Meta:
        name = "AlertCMethod2SecondaryPointLocation"

    alert_clocation: AlertClocation = field(
        metadata={
            "name": "alertCLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        }
    )
    alert_cmethod2_secondary_point_location_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "alertCMethod2SecondaryPointLocationExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            },
        )
    )

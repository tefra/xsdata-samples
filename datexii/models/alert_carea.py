from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.alert_clocation import AlertCLocation
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class AlertCArea:
    alert_clocation_country_code: str = field(
        metadata={
            "name": "alertCLocationCountryCode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "max_length": 1024,
        }
    )
    alert_clocation_table_number: str = field(
        metadata={
            "name": "alertCLocationTableNumber",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "max_length": 1024,
        }
    )
    alert_clocation_table_version: str = field(
        metadata={
            "name": "alertCLocationTableVersion",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
            "max_length": 1024,
        }
    )
    area_location: AlertCLocation = field(
        metadata={
            "name": "areaLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    alert_carea_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_alertCAreaExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )

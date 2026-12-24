from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.alert_cdirection_enum_2 import AlertCDirectionEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.linear_direction_enum_2 import LinearDirectionEnum2
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class AlertCDirection:
    alert_cdirection_coded: AlertCDirectionEnum2 = field(
        metadata={
            "name": "alertCDirectionCoded",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    alert_cdirection_named: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "alertCDirectionNamed",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    alert_caffected_direction: LinearDirectionEnum2 = field(
        metadata={
            "name": "alertCAffectedDirection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        }
    )
    alert_cdirection_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_alertCDirectionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )

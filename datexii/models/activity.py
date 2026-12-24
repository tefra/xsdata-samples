from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.mobility import Mobility
from datexii.models.traffic_element import TrafficElement

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class Activity(TrafficElement):
    mobility_of_activity: Mobility | None = field(
        default=None,
        metadata={
            "name": "mobilityOfActivity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    activity_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_activityExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )

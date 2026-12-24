from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.alert_clinear import AlertCLinear
from datexii.models.extension_type import ExtensionType
from datexii.models.linear_location import LinearLocation
from datexii.models.linear_within_linear_element import (
    LinearWithinLinearElement,
)
from datexii.models.tpeg_linear_location import TpegLinearLocation

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class SingleRoadLinearLocation(LinearLocation):
    tpeg_linear_location: TpegLinearLocation | None = field(
        default=None,
        metadata={
            "name": "tpegLinearLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    alert_clinear: list[AlertCLinear] = field(
        default_factory=list,
        metadata={
            "name": "alertCLinear",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    linear_within_linear_element: list[LinearWithinLinearElement] = field(
        default_factory=list,
        metadata={
            "name": "linearWithinLinearElement",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )
    single_road_linear_location_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_singleRoadLinearLocationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationReferencing",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.alert_clinear import AlertClinear
from siri.models.extension_type import ExtensionType
from siri.models.network_location import NetworkLocation
from siri.models.roadside_reference_point_linear import (
    RoadsideReferencePointLinear,
)
from siri.models.tpeg_linear_location import TpegLinearLocation

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class Linear(NetworkLocation):
    tpeg_linear_location: TpegLinearLocation | None = field(
        default=None,
        metadata={
            "name": "tpegLinearLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    alert_clinear: AlertClinear | None = field(
        default=None,
        metadata={
            "name": "alertCLinear",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    roadside_reference_point_linear: RoadsideReferencePointLinear | None = (
        field(
            default=None,
            metadata={
                "name": "roadsideReferencePointLinear",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
            },
        )
    )
    linear_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "linearExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )

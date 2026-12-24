from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.data_value import DataValue
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class VehicleFlowValue(DataValue):
    vehicle_flow_rate: int = field(
        metadata={
            "name": "vehicleFlowRate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    vehicle_flow_value_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vehicleFlowValueExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )

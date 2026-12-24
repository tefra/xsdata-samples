from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.data_value import DataValue
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class PcuFlowValue(DataValue):
    pcu_flow_rate: int = field(
        metadata={
            "name": "pcuFlowRate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        }
    )
    pcu_flow_value_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_pcuFlowValueExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        },
    )

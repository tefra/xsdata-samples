from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.adrtunnel_category_type_enum_2 import (
    ADRTunnelCategoryTypeEnum2,
)
from datexii.models.condition_1 import Condition1
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class TunnelCategoryCondition(Condition1):
    tunnel_category_type: ADRTunnelCategoryTypeEnum2 = field(
        metadata={
            "name": "tunnelCategoryType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    tunnel_category_condition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_tunnelCategoryConditionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )

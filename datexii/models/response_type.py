from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.response_effect_type_enum_2 import ResponseEffectTypeEnum2
from datexii.models.response_stage_enum_2 import ResponseStageEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class ResponseType:
    effect: ResponseEffectTypeEnum2 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    stage: ResponseStageEnum2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    response_type_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_responseTypeExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )

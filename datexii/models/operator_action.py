from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.operator_action_extension_type import (
    OperatorActionExtensionType,
)
from datexii.models.operator_action_origin_enum_2 import (
    OperatorActionOriginEnum2,
)
from datexii.models.operator_action_status_enum_2 import (
    OperatorActionStatusEnum2,
)
from datexii.models.situation_record import SituationRecord

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class OperatorAction(SituationRecord):
    action_origin: OperatorActionOriginEnum2 | None = field(
        default=None,
        metadata={
            "name": "actionOrigin",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    action_plan_identifier: str | None = field(
        default=None,
        metadata={
            "name": "actionPlanIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
            "max_length": 1024,
        },
    )
    operator_action_status: OperatorActionStatusEnum2 | None = field(
        default=None,
        metadata={
            "name": "operatorActionStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    operator_action_extension: OperatorActionExtensionType | None = field(
        default=None,
        metadata={
            "name": "_operatorActionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmmessage_base_type import (
    AbstractAixmmessageBaseType,
)
from aixm.models.aggregation_type import AggregationType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractAixmmessageType(AbstractAixmmessageBaseType):
    class Meta:
        name = "AbstractAIXMMessageType"

    aggregation_type: AggregationType | None = field(
        default=None,
        metadata={
            "name": "aggregationType",
            "type": "Attribute",
        },
    )

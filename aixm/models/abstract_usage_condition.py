from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_usage_condition_type import (
    AbstractUsageConditionType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractUsageCondition(AbstractUsageConditionType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"

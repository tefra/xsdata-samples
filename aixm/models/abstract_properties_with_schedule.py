from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_properties_with_schedule_type import (
    AbstractPropertiesWithScheduleType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractPropertiesWithSchedule(AbstractPropertiesWithScheduleType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"

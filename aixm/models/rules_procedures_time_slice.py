from __future__ import annotations

from dataclasses import dataclass

from aixm.models.rules_procedures_time_slice_type import (
    RulesProceduresTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RulesProceduresTimeSlice(RulesProceduresTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"

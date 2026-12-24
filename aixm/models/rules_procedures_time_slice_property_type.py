from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.rules_procedures_time_slice import RulesProceduresTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RulesProceduresTimeSlicePropertyType:
    rules_procedures_time_slice: RulesProceduresTimeSlice = field(
        metadata={
            "name": "RulesProceduresTimeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )

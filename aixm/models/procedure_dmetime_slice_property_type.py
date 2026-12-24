from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.procedure_dmetime_slice import ProcedureDmetimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ProcedureDmetimeSlicePropertyType:
    class Meta:
        name = "ProcedureDMETimeSlicePropertyType"

    procedure_dmetime_slice: ProcedureDmetimeSlice = field(
        metadata={
            "name": "ProcedureDMETimeSlice",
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

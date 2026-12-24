from __future__ import annotations

from dataclasses import dataclass

from aixm.models.procedure_dmetime_slice_type import ProcedureDmetimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ProcedureDmetimeSlice(ProcedureDmetimeSliceType):
    class Meta:
        name = "ProcedureDMETimeSlice"
        namespace = "http://www.aixm.aero/schema/5.1.1"

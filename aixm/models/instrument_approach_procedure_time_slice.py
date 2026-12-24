from __future__ import annotations

from dataclasses import dataclass

from aixm.models.instrument_approach_procedure_time_slice_type import (
    InstrumentApproachProcedureTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class InstrumentApproachProcedureTimeSlice(
    InstrumentApproachProcedureTimeSliceType
):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"

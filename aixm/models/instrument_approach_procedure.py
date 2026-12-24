from __future__ import annotations

from dataclasses import dataclass

from aixm.models.instrument_approach_procedure_type import (
    InstrumentApproachProcedureType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class InstrumentApproachProcedure(InstrumentApproachProcedureType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"

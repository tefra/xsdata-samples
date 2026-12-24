from __future__ import annotations

from dataclasses import dataclass

from aixm.models.procedure_transition_leg_type import (
    ProcedureTransitionLegType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ProcedureTransitionLeg(ProcedureTransitionLegType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"

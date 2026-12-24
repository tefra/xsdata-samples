from __future__ import annotations

from dataclasses import dataclass

from aixm.models.procedure_transition_type import ProcedureTransitionType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ProcedureTransition(ProcedureTransitionType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"

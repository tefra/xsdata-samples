from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.procedure_transition import ProcedureTransition

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ProcedureTransitionPropertyType(AbstractAixmpropertyType):
    procedure_transition: ProcedureTransition | None = field(
        metadata={
            "name": "ProcedureTransition",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )

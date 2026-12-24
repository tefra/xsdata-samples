from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.procedure_transition_leg import ProcedureTransitionLeg

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ProcedureTransitionLegPropertyType(AbstractAixmpropertyType):
    procedure_transition_leg: ProcedureTransitionLeg | None = field(
        metadata={
            "name": "ProcedureTransitionLeg",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )

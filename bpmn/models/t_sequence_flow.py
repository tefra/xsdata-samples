from __future__ import annotations

from dataclasses import dataclass, field

from .t_expression import TExpression
from .t_flow_element import TFlowElement

__NAMESPACE__ = "http://www.omg.org/spec/BPMN/20100524/MODEL"


@dataclass(kw_only=True)
class TSequenceFlow(TFlowElement):
    class Meta:
        name = "tSequenceFlow"

    condition_expression: TExpression | None = field(
        default=None,
        metadata={
            "name": "conditionExpression",
            "type": "Element",
            "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
        },
    )
    source_ref: str = field(
        metadata={
            "name": "sourceRef",
            "type": "Attribute",
            "idref": True,
        }
    )
    target_ref: str = field(
        metadata={
            "name": "targetRef",
            "type": "Attribute",
            "idref": True,
        }
    )
    is_immediate: bool | None = field(
        default=None,
        metadata={
            "name": "isImmediate",
            "type": "Attribute",
        },
    )

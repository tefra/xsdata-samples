from __future__ import annotations

from dataclasses import dataclass, field

from .expression import Expression
from .formal_expression import FormalExpression
from .t_base_element import TBaseElement

__NAMESPACE__ = "http://www.omg.org/spec/BPMN/20100524/MODEL"


@dataclass(kw_only=True)
class TResourceAssignmentExpression(TBaseElement):
    class Meta:
        name = "tResourceAssignmentExpression"

    formal_expression_or_expression: FormalExpression | Expression = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "formalExpression",
                    "type": FormalExpression,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "expression",
                    "type": Expression,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
            ),
        }
    )

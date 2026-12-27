from __future__ import annotations

from dataclasses import dataclass, field
from xml.etree.ElementTree import QName

from .resource_assignment_expression import ResourceAssignmentExpression
from .resource_parameter_binding import ResourceParameterBinding
from .t_base_element import TBaseElement

__NAMESPACE__ = "http://www.omg.org/spec/BPMN/20100524/MODEL"


@dataclass(kw_only=True)
class TResourceRole(TBaseElement):
    class Meta:
        name = "tResourceRole"

    resource_ref_or_resource_parameter_binding_or_resource_assignment_expression: list[
        QName | ResourceParameterBinding | ResourceAssignmentExpression
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "resourceRef",
                    "type": QName,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "resourceParameterBinding",
                    "type": ResourceParameterBinding,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "resourceAssignmentExpression",
                    "type": ResourceAssignmentExpression,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
            ),
        },
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )

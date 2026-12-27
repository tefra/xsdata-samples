from __future__ import annotations

from dataclasses import dataclass, field

from .bpmnedge import Bpmnedge
from .bpmnshape import Bpmnshape
from .diagram_element import DiagramElement
from .node import Node

__NAMESPACE__ = "http://www.omg.org/spec/DD/20100524/DI"


@dataclass(kw_only=True)
class Plane(Node):
    class Meta:
        namespace = "http://www.omg.org/spec/DD/20100524/DI"

    bpmnshape_or_bpmnedge_or_diagram_element: list[
        Bpmnshape | Bpmnedge | DiagramElement
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "BPMNShape",
                    "type": Bpmnshape,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/DI",
                },
                {
                    "name": "BPMNEdge",
                    "type": Bpmnedge,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/DI",
                },
                {
                    "name": "DiagramElement",
                    "type": DiagramElement,
                },
            ),
        },
    )

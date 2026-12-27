from __future__ import annotations

from dataclasses import dataclass, field

from .human_performer import HumanPerformer
from .performer import Performer
from .potential_owner import PotentialOwner
from .resource_role import ResourceRole
from .t_callable_element import TCallableElement

__NAMESPACE__ = "http://www.omg.org/spec/BPMN/20100524/MODEL"


@dataclass(kw_only=True)
class TGlobalTask(TCallableElement):
    class Meta:
        name = "tGlobalTask"

    choice: list[
        PotentialOwner | HumanPerformer | Performer | ResourceRole
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "potentialOwner",
                    "type": PotentialOwner,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "humanPerformer",
                    "type": HumanPerformer,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "performer",
                    "type": Performer,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
                {
                    "name": "resourceRole",
                    "type": ResourceRole,
                    "namespace": "http://www.omg.org/spec/BPMN/20100524/MODEL",
                },
            ),
        },
    )

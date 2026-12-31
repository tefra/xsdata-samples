from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.control_action_structure import ControlActionStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionPayloadGroupControlActions:
    class Meta:
        global_type = False

    control_action: list[ControlActionStructure] = field(
        default_factory=list,
        metadata={
            "name": "ControlAction",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )

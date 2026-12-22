from __future__ import annotations

from dataclasses import dataclass

from siri.models.control_action_request_structure import (
    ControlActionRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionRequest1(ControlActionRequestStructure):
    """
    Request for information about Control Actions.
    """

    class Meta:
        name = "ControlActionRequest"
        namespace = "http://www.siri.org.uk/siri"

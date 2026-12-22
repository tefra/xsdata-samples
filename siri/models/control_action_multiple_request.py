from __future__ import annotations

from dataclasses import dataclass

from siri.models.control_action_multiple_request_structure import (
    ControlActionMultipleRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionMultipleRequest(ControlActionMultipleRequestStructure):
    """
    Request for information about Stop Visits, i.e. arrivals and departures
    at multiple stops stop.

    SIRI 1.3.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

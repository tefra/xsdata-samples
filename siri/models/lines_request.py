from __future__ import annotations

from dataclasses import dataclass

from siri.models.lines_discovery_request_structure import (
    LinesDiscoveryRequestStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class LinesRequest(LinesDiscoveryRequestStructure):
    """
    Requests a list of the LINEs covered by a Producer.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

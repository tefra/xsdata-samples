from __future__ import annotations

from dataclasses import dataclass

from siri.models.destination_ref_structure import DestinationRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DestinationRef(DestinationRefStructure):
    """
    Reference to the destination SCHEDULED STOP POINT of the journey.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

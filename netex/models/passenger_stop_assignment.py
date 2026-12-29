from __future__ import annotations

from dataclasses import dataclass

from .passenger_stop_assignment_version_structure import (
    PassengerStopAssignmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerStopAssignment(PassengerStopAssignmentVersionStructure):
    """
    The default allocation of a SCHEDULED STOP POINT to a specific STOP
    PLACE, and also possibly a QUAY and BOARDING POSITION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

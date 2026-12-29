from __future__ import annotations

from dataclasses import dataclass

from .deck_entrance_assignments_rel_structure import (
    PassengerBoardingPositionAssignmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerBoardingPositionAssignment(
    PassengerBoardingPositionAssignmentVersionStructure
):
    """
    The default allocation of a SCHEDULED STOP POINT to a specific STOP
    PLACE, and also possibly a QUAY and BOARDING POSITION.

    NB Renamed from TRAIN STOP ASSIGNMENT in v2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

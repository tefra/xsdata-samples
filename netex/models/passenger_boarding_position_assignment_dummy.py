from __future__ import annotations

from dataclasses import dataclass

from .deck_entrance_assignments_rel_structure import (
    PassengerBoardingPositionAssignmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PassengerBoardingPositionAssignmentDummy(
    PassengerBoardingPositionAssignmentVersionStructure
):
    """
    Assignment of a SCHEDULED STOP POINT to a STOP PLACE and QUAY, etc.
    """

    class Meta:
        name = "PassengerBoardingPositionAssignment_Dummy"
        namespace = "http://www.netex.org.uk/netex"

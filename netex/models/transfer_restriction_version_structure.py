from __future__ import annotations

from dataclasses import dataclass, field

from .assignment_version_structure import AssignmentVersionStructure
from .scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from .transfer_constraint_type_enumeration import (
    TransferConstraintTypeEnumeration,
)
from .type_of_transfer_ref import TypeOfTransferRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TransferRestrictionVersionStructure(AssignmentVersionStructure):
    """
    Type for TRANSFER RESTRICTION.

    Attributes:
        type_of_transfer_ref:
        both_ways: Whether timings and validity applies to both
            directions (true) or just to the from-to direction of the
            TRANSFER.
        restriction_type: Nature of restriction.
        from_point_ref: From POINT of TRANSFER RESTRICTION.
        to_point_ref: TO POINT of TRANSFER RESTRICTION.
    """

    class Meta:
        name = "TransferRestriction_VersionStructure"

    type_of_transfer_ref: TypeOfTransferRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfTransferRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    both_ways: bool | None = field(
        default=None,
        metadata={
            "name": "BothWays",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    restriction_type: TransferConstraintTypeEnumeration = field(
        metadata={
            "name": "RestrictionType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    from_point_ref: ScheduledStopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "FromPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    to_point_ref: ScheduledStopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "ToPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

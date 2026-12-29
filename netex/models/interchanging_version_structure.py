from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .all_public_transport_modes_enumeration import (
    AllPublicTransportModesEnumeration,
)
from .register_break_of_journey_enumeration import (
    RegisterBreakOfJourneyEnumeration,
)
from .usage_parameter_version_structure import UsageParameterVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class InterchangingVersionStructure(UsageParameterVersionStructure):
    """
    Type for INTERCHANGING.

    Attributes:
        can_interchange: Whether an interchange can be made.
        from_mode: PT MODE from which interchange is made.
        to_mode: PT MODE to which interchange is made.
        maximum_number_of_interchanges: Maximum number of interchanges
            between SERVICE JOURNEYs that can be made in a single TRIP.
        maximum_time_to_make_atransfer: Whether fare for return trip is
            simply double the single fare.
        can_break_journey: Whether the Journey can be interrupted, i.e.
            leave stop point and return.
        cross_border: Whether interchanging crosses a border.
        register_break_of_journey: Whether the Journey can be
            interrupted, i.e. leave stop point and return. +v1.1
    """

    class Meta:
        name = "Interchanging_VersionStructure"

    can_interchange: bool | None = field(
        default=None,
        metadata={
            "name": "CanInterchange",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    from_mode: AllPublicTransportModesEnumeration | None = field(
        default=None,
        metadata={
            "name": "FromMode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    to_mode: AllPublicTransportModesEnumeration | None = field(
        default=None,
        metadata={
            "name": "ToMode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_number_of_interchanges: int | None = field(
        default=None,
        metadata={
            "name": "MaximumNumberOfInterchanges",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_time_to_make_atransfer: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumTimeToMakeATransfer",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    can_break_journey: bool | None = field(
        default=None,
        metadata={
            "name": "CanBreakJourney",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    cross_border: bool | None = field(
        default=None,
        metadata={
            "name": "CrossBorder",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    register_break_of_journey: RegisterBreakOfJourneyEnumeration | None = (
        field(
            default=None,
            metadata={
                "name": "RegisterBreakOfJourney",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )

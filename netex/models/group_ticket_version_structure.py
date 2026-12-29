from __future__ import annotations

from dataclasses import dataclass, field

from .companion_profiles_rel_structure import CompanionProfilesRelStructure
from .group_booking_facility import GroupBookingFacility
from .group_check_in_enumeration import GroupCheckInEnumeration
from .group_size_changes_enumeration import GroupSizeChangesEnumeration
from .group_ticketing_enumeration import GroupTicketingEnumeration
from .per_basis_enumeration import PerBasisEnumeration
from .type_of_concession_ref import TypeOfConcessionRef
from .usage_parameter_version_structure import UsageParameterVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupTicketVersionStructure(UsageParameterVersionStructure):
    """
    Type for GROUP TICKET.

    Attributes:
        type_of_concession_ref:
        minimum_number_of_persons: Minimal number of persons overall
            allowed on GROUP TICKET.
        maximum_number_of_persons: Maximum number of persons overall
            allowed on GROUP TICKET (card holders and companions).
        minimum_number_of_card_holders: Minimum number of card holders
            needed on GROUP TICKET, if any.
        companion_profiles: Minimum and maximum numbers of users in each
            category allowed on GROUP TICKET.
        pricing_basis: Whether pricing is per person or for whole group.
        maximum_persons_free: Minimum number of free people allowed on
            ticket.
        maximum_persons_discounted: Minimum number of discounted persons
            allowed on GROUP TICKET.
        discount_only_for_first_person: Whether there is only a discount
            for the first person in the group.
        one_for_npersons: Discount is given as one free place for n
            people. Intermediate numbers are rounded down.
        group_size_changes: Possibilities for changing the number of
            people in the group.
        ticketing: Nature of tickets issued for group
        joint_check_in: Whether the group must check in together.
        group_booking_facility:
    """

    class Meta:
        name = "GroupTicket_VersionStructure"

    type_of_concession_ref: TypeOfConcessionRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfConcessionRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_number_of_persons: int | None = field(
        default=None,
        metadata={
            "name": "MinimumNumberOfPersons",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_number_of_persons: int | None = field(
        default=None,
        metadata={
            "name": "MaximumNumberOfPersons",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_number_of_card_holders: int | None = field(
        default=None,
        metadata={
            "name": "MinimumNumberOfCardHolders",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    companion_profiles: CompanionProfilesRelStructure | None = field(
        default=None,
        metadata={
            "name": "companionProfiles",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    pricing_basis: PerBasisEnumeration | None = field(
        default=None,
        metadata={
            "name": "PricingBasis",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_persons_free: int | None = field(
        default=None,
        metadata={
            "name": "MaximumPersonsFree",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_persons_discounted: int | None = field(
        default=None,
        metadata={
            "name": "MaximumPersonsDiscounted",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    discount_only_for_first_person: bool | None = field(
        default=None,
        metadata={
            "name": "DiscountOnlyForFirstPerson",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    one_for_npersons: int | None = field(
        default=None,
        metadata={
            "name": "OneForNPersons",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    group_size_changes: GroupSizeChangesEnumeration | None = field(
        default=None,
        metadata={
            "name": "GroupSizeChanges",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    ticketing: GroupTicketingEnumeration | None = field(
        default=None,
        metadata={
            "name": "Ticketing",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    joint_check_in: GroupCheckInEnumeration | None = field(
        default=None,
        metadata={
            "name": "JointCheckIn",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    group_booking_facility: GroupBookingFacility | None = field(
        default=None,
        metadata={
            "name": "GroupBookingFacility",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

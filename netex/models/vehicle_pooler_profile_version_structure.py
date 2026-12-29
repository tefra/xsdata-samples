from __future__ import annotations

from dataclasses import dataclass, field

from .user_profile_ref_structure import UserProfileRefStructure
from .user_profile_version_structure import UserProfileVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehiclePoolerProfileVersionStructure(UserProfileVersionStructure):
    """
    Type for VEHICLE POOLER PROFILE.

    Attributes:
        host_user_profile_ref: Host user profile offering these pooler
            preferences
        smoking_allowed: Whether pets are is allowed by the host pooler.
        pets_allowed: Whether smoking is allowed by the host pooler.
        luggage_allowed: Whether the pooler is prepared to carry luggage
            for the passenger. The nature of the luggage accepted can be
            specified by one or more separate LUGGAGE ALLOWANCE
            elements. (It may be different on different journeys)
        detour_accepted: Whether the pooler is prepared to make a
            detour.
    """

    class Meta:
        name = "VehiclePoolerProfile_VersionStructure"

    host_user_profile_ref: UserProfileRefStructure | None = field(
        default=None,
        metadata={
            "name": "HostUserProfileRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    smoking_allowed: bool | None = field(
        default=None,
        metadata={
            "name": "SmokingAllowed",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    pets_allowed: bool | None = field(
        default=None,
        metadata={
            "name": "PetsAllowed",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    luggage_allowed: bool | None = field(
        default=None,
        metadata={
            "name": "LuggageAllowed",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    detour_accepted: bool | None = field(
        default=None,
        metadata={
            "name": "DetourAccepted",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )

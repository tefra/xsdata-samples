from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from decimal import Decimal

from xsdata.models.datatype import XmlPeriod

from .companion_profiles_rel_structure import CompanionProfilesRelStructure
from .discount_basis_enumeration import DiscountBasisEnumeration
from .gender_limitation import GenderLimitation
from .proof_of_identity_enumeration import ProofOfIdentityEnumeration
from .residential_qualifications_rel_structure import (
    ResidentialQualificationsRelStructure,
)
from .type_of_concession_ref import TypeOfConcessionRef
from .types_of_proof_refs_rel_structure import TypesOfProofRefsRelStructure
from .usage_parameter_version_structure import UsageParameterVersionStructure
from .user_profile_ref_structure import UserProfileRefStructure
from .user_type_enumeration import UserTypeEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class UserProfileVersionStructure(UsageParameterVersionStructure):
    """
    Type for USER PROFILE.

    Attributes:
        base_user_profile_ref: Base Profile on which this User profile
            is based. Assume all properties from base that are not
            explicitly stated on subprofile.
        type_of_concession_ref:
        user_type: Classification of user profile.
        minimum_age: Minimum age to be eligible for profile.
        maximum_age: Maximum age to be eligible for profile.
        month_day_on_which_age_applies: Date on which Age Applies, if
            fixed annually.
        minimum_height: Minimum height to be eligible for profile.
        maximum_height: Maximum height to be eligible for profile.
        local_resident: Whether user must be Local Resident.
        resides: Residential qualification to be eligible. If multiple
            are possible, combined with OR.
        gender_limitation:
        proof_required: Type of document accepted as proof of
            eligibility.
        types_of_proof_required_ref: Types of document required as proof
            of identify. DEPRECATED. Use typesOfProofAcceptedRef. -V2.0
        types_of_proof_accepted_ref: Types of document accepted as proof
            of identify - open values. +v2.0
        discount_basis: Nature of discount for this profile.
        companion_profiles: Minimum and maximum numbers of users in each
            category allowed on GROUP TICKET.
    """

    class Meta:
        name = "UserProfile_VersionStructure"

    base_user_profile_ref: UserProfileRefStructure | None = field(
        default=None,
        metadata={
            "name": "BaseUserProfileRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    type_of_concession_ref: TypeOfConcessionRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfConcessionRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    user_type: UserTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "UserType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_age: int | None = field(
        default=None,
        metadata={
            "name": "MinimumAge",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_age: int | None = field(
        default=None,
        metadata={
            "name": "MaximumAge",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    month_day_on_which_age_applies: XmlPeriod | None = field(
        default=None,
        metadata={
            "name": "MonthDayOnWhichAgeApplies",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "MinimumHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "MaximumHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    local_resident: bool | None = field(
        default=None,
        metadata={
            "name": "LocalResident",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    resides: ResidentialQualificationsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    gender_limitation: GenderLimitation | None = field(
        default=None,
        metadata={
            "name": "GenderLimitation",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    proof_required: Sequence[ProofOfIdentityEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "ProofRequired",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    types_of_proof_required_ref: TypesOfProofRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "typesOfProofRequiredRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    types_of_proof_accepted_ref: TypesOfProofRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "typesOfProofAcceptedRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    discount_basis: DiscountBasisEnumeration | None = field(
        default=None,
        metadata={
            "name": "DiscountBasis",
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

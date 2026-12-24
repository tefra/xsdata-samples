from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.energy_source_enum_4 import EnergySourceEnum4
from datexii.models.extension_type import ExtensionType
from datexii.models.linked_right_specification import LinkedRightSpecification
from datexii.models.multilingual_string import MultilingualString
from datexii.models.payment import Payment
from datexii.models.rate_table_versioned_reference_2 import (
    RateTableVersionedReference2,
)
from datexii.models.user_qualification_2 import UserQualification2
from datexii.models.vehicle_characteristics import VehicleCharacteristics

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class Qualification2:
    class Meta:
        name = "Qualification"

    with_reservation: bool | None = field(
        default=None,
        metadata={
            "name": "withReservation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    propulsion_energy_type: list[EnergySourceEnum4] = field(
        default_factory=list,
        metadata={
            "name": "propulsionEnergyType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    no_fee_to_use: bool | None = field(
        default=None,
        metadata={
            "name": "noFeeToUse",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    with_membership: bool | None = field(
        default=None,
        metadata={
            "name": "withMembership",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    membership_name: list[MultilingualString] = field(
        default_factory=list,
        metadata={
            "name": "membershipName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    member_of_other_rate_table: bool | None = field(
        default=None,
        metadata={
            "name": "memberOfOtherRateTable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    rate_table_member: list[RateTableVersionedReference2] = field(
        default_factory=list,
        metadata={
            "name": "rateTableMember",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    active_assigned_right: str | None = field(
        default=None,
        metadata={
            "name": "activeAssignedRight",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "max_length": 1024,
        },
    )
    payment: list[Payment] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    vehicle_characteristics: list[VehicleCharacteristics] = field(
        default_factory=list,
        metadata={
            "name": "vehicleCharacteristics",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    linked_right_specification: LinkedRightSpecification | None = field(
        default=None,
        metadata={
            "name": "linkedRightSpecification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    user_qualification: list[UserQualification2] = field(
        default_factory=list,
        metadata={
            "name": "userQualification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    qualification_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_qualificationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )

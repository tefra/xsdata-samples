from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.energy_source_enum_3 import EnergySourceEnum3
from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString
from datexii.models.payment_method import PaymentMethod
from datexii.models.rate_table_versioned_reference_1 import (
    RateTableVersionedReference1,
)
from datexii.models.user_qualification_1 import UserQualification1
from datexii.models.vehicle_characteristics import VehicleCharacteristics

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


@dataclass(kw_only=True)
class Qualification1:
    class Meta:
        name = "Qualification"

    with_reservation: bool | None = field(
        default=None,
        metadata={
            "name": "withReservation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    propulsion_energy_type: list[EnergySourceEnum3] = field(
        default_factory=list,
        metadata={
            "name": "propulsionEnergyType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    no_fee_to_use: bool | None = field(
        default=None,
        metadata={
            "name": "noFeeToUse",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    with_membership: bool | None = field(
        default=None,
        metadata={
            "name": "withMembership",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    membership_name: list[MultilingualString] = field(
        default_factory=list,
        metadata={
            "name": "membershipName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    member_of_other_rate_table: bool | None = field(
        default=None,
        metadata={
            "name": "memberOfOtherRateTable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    rate_table_member: list[RateTableVersionedReference1] = field(
        default_factory=list,
        metadata={
            "name": "rateTableMember",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    active_assigned_right: str | None = field(
        default=None,
        metadata={
            "name": "activeAssignedRight",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
            "max_length": 1024,
        },
    )
    payment_method: list[PaymentMethod] = field(
        default_factory=list,
        metadata={
            "name": "paymentMethod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    vehicle_characteristics: list[VehicleCharacteristics] = field(
        default_factory=list,
        metadata={
            "name": "vehicleCharacteristics",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    user_qualification: list[UserQualification1] = field(
        default_factory=list,
        metadata={
            "name": "userQualification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )
    qualification_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_qualificationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/facilities",
        },
    )

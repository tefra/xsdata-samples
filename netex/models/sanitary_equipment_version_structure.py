from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from decimal import Decimal

from .accessibility_assessment import AccessibilityAssessment
from .gender_limitation_enumeration import GenderLimitationEnumeration
from .passenger_equipment_version_structure import (
    PassengerEquipmentVersionStructure,
)
from .payment_method_enumeration import PaymentMethodEnumeration
from .sanitary_facility_list import SanitaryFacilityList
from .staffing_enumeration import StaffingEnumeration
from .toilets_type_enumeration import ToiletsTypeEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SanitaryEquipmentVersionStructure(PassengerEquipmentVersionStructure):
    """
    Type for a SANITARY FACILITY EQUIPMENT.

    Attributes:
        accessibility_assessment:
        gender: Gender required to use facility.
        sanitary_facility_list:
        number_of_toilets: Number of Toilets
        free_to_use: Whether toilets are free to use.
        charge: Charge for using the facility.
        currency: Currency of Charge for using the facility.
        payment_methods: Methods of payment allowed.
        change_available: Whether change is available. +v1.1
        wheelchair_turning_circle: Turning circle radius for a
            wheelchair.
        support_bar_height: Height of the support bar (when there is
            one). +v1.1
        call_button_available: Whether a call button is available. +v1.1
        sharps_disposal: Whether there is a facility for the disposal of
            sharps in toilet.
        staffing: Staffing of facility.
        locked_access: Whether toilet may be locked end thus a key is
            needed (or an equivalent tool) to access.+v1.1
        key_scheme: Key issuing scheme under which facility is
            accessible.
        hand_washing: Whether the toilets have a sink allowing hand
            washing with soap.
        drinking_water: Whether the tap inside the toilet supplies
            drinking water.
        toilets_type: Indicates the position of using the toilet.
    """

    class Meta:
        name = "SanitaryEquipment_VersionStructure"

    accessibility_assessment: AccessibilityAssessment | None = field(
        default=None,
        metadata={
            "name": "AccessibilityAssessment",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    gender: GenderLimitationEnumeration | None = field(
        default=None,
        metadata={
            "name": "Gender",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    sanitary_facility_list: SanitaryFacilityList | None = field(
        default=None,
        metadata={
            "name": "SanitaryFacilityList",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    number_of_toilets: int | None = field(
        default=None,
        metadata={
            "name": "NumberOfToilets",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    free_to_use: bool | None = field(
        default=None,
        metadata={
            "name": "FreeToUse",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    charge: Decimal | None = field(
        default=None,
        metadata={
            "name": "Charge",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    currency: str | None = field(
        default=None,
        metadata={
            "name": "Currency",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_length": 3,
            "max_length": 3,
            "pattern": r"^(?:[A-Z][A-Z][A-Z])$",
        },
    )
    payment_methods: Sequence[PaymentMethodEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "PaymentMethods",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )
    change_available: bool | None = field(
        default=None,
        metadata={
            "name": "ChangeAvailable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    wheelchair_turning_circle: Decimal | None = field(
        default=None,
        metadata={
            "name": "WheelchairTurningCircle",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    support_bar_height: Decimal | None = field(
        default=None,
        metadata={
            "name": "SupportBarHeight",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    call_button_available: bool | None = field(
        default=None,
        metadata={
            "name": "CallButtonAvailable",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    sharps_disposal: bool | None = field(
        default=None,
        metadata={
            "name": "SharpsDisposal",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    staffing: StaffingEnumeration | None = field(
        default=None,
        metadata={
            "name": "Staffing",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    locked_access: bool | None = field(
        default=None,
        metadata={
            "name": "LockedAccess",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    key_scheme: str | None = field(
        default=None,
        metadata={
            "name": "KeyScheme",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    hand_washing: bool | None = field(
        default=None,
        metadata={
            "name": "HandWashing",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    drinking_water: bool | None = field(
        default=None,
        metadata={
            "name": "DrinkingWater",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    toilets_type: ToiletsTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "ToiletsType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

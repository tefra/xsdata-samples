from __future__ import annotations

from dataclasses import dataclass, field

from travelport.models.type_element_status_7 import TypeElementStatus7
from travelport.models.type_product_6 import TypeProduct6
from travelport.models.type_provider_reservation_specific_info_6 import (
    TypeProviderReservationSpecificInfo6,
)

__NAMESPACE__ = "http://www.travelport.com/schema/common_v38_0"


@dataclass(kw_only=True)
class LoyaltyCard6:
    """
    Provider loyalty card information.

    Parameters
    ----------
    provider_reservation_specific_info
    key
    supplier_code
        The code used to identify the Loyalty supplier, e.g. AA, ZE, MC
    alliance_level
    membership_program
        Loyalty Program membership Id of the traveler specific to Amtrak(2V)
        Guest Rewards
    el_stat
        This attribute is used to show the action results of an element.
        Possible values are "A" (when elements have been added to the UR)
        and "M" (when existing elements have been modified). Response only.
    key_override
        If a duplicate key is found where we are adding elements in some
        cases like URAdd, then instead of erroring out set this attribute to
        true.
    card_number
    status
    membership_status
    free_text
    supplier_type
    level
    priority_code
    vendor_location_ref
    """

    class Meta:
        name = "LoyaltyCard"
        namespace = "http://www.travelport.com/schema/common_v38_0"

    provider_reservation_specific_info: list[
        TypeProviderReservationSpecificInfo6
    ] = field(
        default_factory=list,
        metadata={
            "name": "ProviderReservationSpecificInfo",
            "type": "Element",
            "max_occurs": 999,
        },
    )
    key: str | None = field(
        default=None,
        metadata={
            "name": "Key",
            "type": "Attribute",
        },
    )
    supplier_code: str = field(
        metadata={
            "name": "SupplierCode",
            "type": "Attribute",
            "length": 2,
        }
    )
    alliance_level: str | None = field(
        default=None,
        metadata={
            "name": "AllianceLevel",
            "type": "Attribute",
        },
    )
    membership_program: str | None = field(
        default=None,
        metadata={
            "name": "MembershipProgram",
            "type": "Attribute",
            "min_length": 1,
            "max_length": 32,
        },
    )
    el_stat: TypeElementStatus7 | None = field(
        default=None,
        metadata={
            "name": "ElStat",
            "type": "Attribute",
        },
    )
    key_override: bool | None = field(
        default=None,
        metadata={
            "name": "KeyOverride",
            "type": "Attribute",
        },
    )
    card_number: str = field(
        metadata={
            "name": "CardNumber",
            "type": "Attribute",
            "min_length": 1,
            "max_length": 36,
        }
    )
    status: str | None = field(
        default=None,
        metadata={
            "name": "Status",
            "type": "Attribute",
        },
    )
    membership_status: str | None = field(
        default=None,
        metadata={
            "name": "MembershipStatus",
            "type": "Attribute",
        },
    )
    free_text: str | None = field(
        default=None,
        metadata={
            "name": "FreeText",
            "type": "Attribute",
        },
    )
    supplier_type: TypeProduct6 | None = field(
        default=None,
        metadata={
            "name": "SupplierType",
            "type": "Attribute",
        },
    )
    level: str | None = field(
        default=None,
        metadata={
            "name": "Level",
            "type": "Attribute",
            "pattern": r"[a-zA-Z0-9]{1,1}",
        },
    )
    priority_code: str | None = field(
        default=None,
        metadata={
            "name": "PriorityCode",
            "type": "Attribute",
            "pattern": r"[a-zA-Z0-9]{1,1}",
        },
    )
    vendor_location_ref: str | None = field(
        default=None,
        metadata={
            "name": "VendorLocationRef",
            "type": "Attribute",
        },
    )

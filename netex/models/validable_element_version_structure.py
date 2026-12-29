from __future__ import annotations

from dataclasses import dataclass, field

from .amount_of_price_unit_refs_rel_structure import (
    AmountOfPriceUnitRefsRelStructure,
)
from .discount_right_refs_rel_structure import DiscountRightRefsRelStructure
from .fare_element_in_sequence_refs_rel_structure import (
    FareElementInSequenceRefsRelStructure,
)
from .fare_structure_element_refs_rel_structure import (
    FareStructureElementRefsRelStructure,
)
from .priceable_object_version_structure import PriceableObjectVersionStructure
from .third_party_product_refs_rel_structure import (
    ThirdPartyProductRefsRelStructure,
)
from .validable_element_prices_rel_structure import (
    ValidableElementPricesRelStructure,
)
from .validity_parameter_assignments_rel_structure import (
    ValidityParameterAssignmentsRelStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ValidableElementVersionStructure(PriceableObjectVersionStructure):
    """
    Type for VALIDABLE ELEMENT.

    Attributes:
        fare_structure_elements: FARE STRUCTURE ELEMENTs associated with
            VALIDABLE ELEMENT.
        fare_elements_in_sequence: FARE STRUCTURE ELEMENTs associated
            with VALIDABLE ELEMENT.
        discount_rights: USAGE DISCOUNT RIGHTs associated with VALIDABLE
            ELEMENT.
        amount_of_price_units: AMOUNT OF PRICE units associated with
            VALIDABLE ELEMENT.
        third_party_products: THIRD PARTY PRODUCTS associated with
            VALIDABLE ELEMENT.
        validity_parameter_assignments: VALIDITY PARAMETER ASSIGNMENTs
            associated with VALIDABLE. ELEMENT.
        prices: PRICEs for VALIDABLE ELEMENT.
    """

    class Meta:
        name = "ValidableElement_VersionStructure"

    fare_structure_elements: FareStructureElementRefsRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "fareStructureElements",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    fare_elements_in_sequence: FareElementInSequenceRefsRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "fareElementsInSequence",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    discount_rights: DiscountRightRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "discountRights",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    amount_of_price_units: AmountOfPriceUnitRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "amountOfPriceUnits",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    third_party_products: ThirdPartyProductRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "thirdPartyProducts",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    validity_parameter_assignments: (
        ValidityParameterAssignmentsRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "validityParameterAssignments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    prices: ValidableElementPricesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )

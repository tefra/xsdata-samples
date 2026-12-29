from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/core-types/v1"
)


@dataclass(kw_only=True)
class QuantityType:
    """
    - UniqueID: UNDT000009
    - Acronym: CCT
    - DictionaryEntryName: Quantity. Type
    - Version: 2.01
    - Definition: A counted number of non-monetary units possibly including
      fractions.
    - PrimaryRepresentationTerm: Quantity
    - PrimitiveType: decimal
    """

    value: Decimal = field()
    unit_code: str | None = field(
        default=None,
        metadata={
            "name": "unitCode",
            "type": "Attribute",
            "doc": (
                "- Name: Quantity. Unit. Code\n- Definition: The unit of the "
                "quantity\n- PrimitiveType: string"
            ),
        },
    )
    unit_code_list_id: str | None = field(
        default=None,
        metadata={
            "name": "unitCodeListID",
            "type": "Attribute",
            "doc": (
                "- Name: Quantity Unit. Code List. Identifier\n- Definition: "
                "The quantity unit code list.\n- PrimitiveType: string"
            ),
        },
    )
    unit_code_list_agency_id: str | None = field(
        default=None,
        metadata={
            "name": "unitCodeListAgencyID",
            "type": "Attribute",
            "doc": (
                "- Name: Quantity Unit. Code List Agency. Identifier\n- "
                "Definition: The identification of the agency that maintains "
                "the quantity unit code list\n- PrimitiveType: string"
            ),
        },
    )
    unit_code_list_agency_name: str | None = field(
        default=None,
        metadata={
            "name": "unitCodeListAgencyName",
            "type": "Attribute",
            "doc": (
                "- Name: Quantity Unit. Code List Agency. Name\n- Definition: "
                "The name of the agency which maintains the quantity unit code"
                " list.\n- PrimitiveType: string"
            ),
        },
    )

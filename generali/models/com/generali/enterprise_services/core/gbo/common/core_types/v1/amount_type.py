from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/core-types/v1"
)


@dataclass(kw_only=True)
class AmountType:
    """
    - UniqueID: UNDT000001
    - Acronym: CCT
    - DictionaryEntryName: Amount. Type
    - Version: 2.01
    - Definition: A number of monetary units specified in a currency where
      the unit of the currency is explicit or implied.
    - PrimaryRepresentationTerm: Amount
    - PrimitiveType: decimal
    """

    value: Decimal | None = field(
        metadata={
            "nillable": True,
        }
    )
    currency_id: str | None = field(
        default=None,
        metadata={
            "name": "currencyID",
            "type": "Attribute",
            "doc": (
                "- Name: Amount. Currency. Identifier\n- Definition: The "
                "currency of the amount.\n- PrimitiveType: string"
            ),
        },
    )
    currency_code_list_version_id: str | None = field(
        default=None,
        metadata={
            "name": "currencyCodeListVersionID",
            "type": "Attribute",
            "doc": (
                "- Name: Amount Currency. Code List Version. Identifier\n- "
                "Definition: The VersionID of the UN/ECE Rec9 code list.\n- "
                "PrimitiveType: string"
            ),
        },
    )
    unit_code: str | None = field(
        default=None,
        metadata={
            "name": "unitCode",
            "type": "Attribute",
            "doc": (
                "- Name: Amount. Unit Code\n- Definition: The unit of the "
                "amount.\n- PrimitiveType: string"
            ),
        },
    )

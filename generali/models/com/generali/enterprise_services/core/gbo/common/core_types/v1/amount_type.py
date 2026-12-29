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

    :ivar value:
    :ivar currency_id:

        - Name: Amount. Currency. Identifier
        - Definition: The currency of the amount.
        - PrimitiveType: string
    :ivar currency_code_list_version_id:

        - Name: Amount Currency. Code List Version. Identifier
        - Definition: The VersionID of the UN/ECE Rec9 code list.
        - PrimitiveType: string
    :ivar unit_code:

        - Name: Amount. Unit Code
        - Definition: The unit of the amount.
        - PrimitiveType: string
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
        },
    )
    currency_code_list_version_id: str | None = field(
        default=None,
        metadata={
            "name": "currencyCodeListVersionID",
            "type": "Attribute",
        },
    )
    unit_code: str | None = field(
        default=None,
        metadata={
            "name": "unitCode",
            "type": "Attribute",
        },
    )

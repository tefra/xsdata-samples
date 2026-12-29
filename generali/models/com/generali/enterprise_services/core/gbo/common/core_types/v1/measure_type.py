from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/core-types/v1"
)


@dataclass(kw_only=True)
class MeasureType:
    """
    - UniqueID: UNDT000007
    - Acronym: CCT
    - DictionaryEntryName: Measure. Type
    - Version: 2.01
    - Definition: A numeric value determined by measuring an object along
      with the specified unit of measure.
    - PrimaryRepresentationTerm: Measure
    - PrimitiveType: decimal
    """

    value: Decimal = field()
    unit_code: str | None = field(
        default=None,
        metadata={
            "name": "unitCode",
            "type": "Attribute",
            "doc": (
                "- Name: Measure. Unit. Code\n- Definition: The type of unit "
                "of measure.\n- PrimitiveType: string"
            ),
        },
    )
    unit_code_list_version_id: str | None = field(
        default=None,
        metadata={
            "name": "unitCodeListVersionID",
            "type": "Attribute",
            "doc": (
                "- Name: Measure Unit. Code List Version. Identifier\n- "
                "Definition: The version of the measure unit code list.\n- "
                "PrimitiveType: string"
            ),
        },
    )

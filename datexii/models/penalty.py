from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from datexii.models.extension_type import ExtensionType
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


@dataclass(kw_only=True)
class Penalty:
    amount_due: Decimal = field(
        metadata={
            "name": "amountDue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
            "total_digits": 8,
            "fraction_digits": 2,
        }
    )
    penalty_description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "penaltyDescription",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    penalty_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_penaltyExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )

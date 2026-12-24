from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_1 import Condition1
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


@dataclass(kw_only=True)
class TariffCondition(Condition1):
    tariff_paid: bool = field(
        metadata={
            "name": "tariffPaid",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        }
    )
    tariff_condition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_tariffConditionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )

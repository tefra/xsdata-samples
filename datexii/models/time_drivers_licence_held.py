from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from datexii.models.comparison_operator_enum_2 import ComparisonOperatorEnum2
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class TimeDriversLicenceHeld:
    value: XmlDuration = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    comparison_operator: ComparisonOperatorEnum2 = field(
        metadata={
            "name": "comparisonOperator",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    time_drivers_licence_held_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_timeDriversLicenceHeldExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.activity_enum_2 import ActivityEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.regulation_enum_2 import RegulationEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class PermitsAndProhibitions:
    activity: ActivityEnum2 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    regulation: RegulationEnum2 = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    permits_and_prohibitions_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_permitsAndProhibitionsExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )

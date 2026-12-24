from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.operator_action import OperatorAction
from datexii.models.roadside_assistance_type_enum_2 import (
    RoadsideAssistanceTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class RoadsideAssistance(OperatorAction):
    roadside_assistance_type: RoadsideAssistanceTypeEnum2 = field(
        metadata={
            "name": "roadsideAssistanceType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    roadside_assistance_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_roadsideAssistanceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )

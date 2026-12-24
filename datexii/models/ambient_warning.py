from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.ambient_warning_type_enum_2 import AmbientWarningTypeEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.warning import Warning

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class AmbientWarning(Warning):
    ambient_warning_type: AmbientWarningTypeEnum2 = field(
        metadata={
            "name": "ambientWarningType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        }
    )
    ambient_warning_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_ambientWarningExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.data_value import DataValue
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class MicrogramsConcentrationValue(DataValue):
    micrograms_concentration: float = field(
        metadata={
            "name": "microgramsConcentration",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    micrograms_concentration_value_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_microgramsConcentrationValueExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )

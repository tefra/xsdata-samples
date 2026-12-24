from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.data_value import DataValue
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class ApplicationRateValue(DataValue):
    application_rate: float = field(
        metadata={
            "name": "applicationRate",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    application_rate_value_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_applicationRateValueExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.status_validity import StatusValidity

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ValidityByTime(StatusValidity):
    status_time: XmlDateTime = field(
        metadata={
            "name": "statusTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    validity_by_time_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_validityByTimeExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )

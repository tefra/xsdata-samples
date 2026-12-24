from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.status_validity import StatusValidity

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class ValidityByOffset(StatusValidity):
    status_time_offset_to_origin: float = field(
        metadata={
            "name": "statusTimeOffsetToOrigin",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    validity_by_offset_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_validityByOffsetExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )

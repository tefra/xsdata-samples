from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class AxleSpacing:
    axle_spacing: float = field(
        metadata={
            "name": "axleSpacing",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    axle_spacing_sequence_identifier: int = field(
        metadata={
            "name": "axleSpacingSequenceIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    axle_spacing_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_axleSpacingExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )

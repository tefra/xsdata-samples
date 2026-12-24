from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class DisplayGeometry:
    pixels_across: int | None = field(
        default=None,
        metadata={
            "name": "pixelsAcross",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    pixels_down: int | None = field(
        default=None,
        metadata={
            "name": "pixelsDown",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    display_height: float | None = field(
        default=None,
        metadata={
            "name": "displayHeight",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    display_width: float | None = field(
        default=None,
        metadata={
            "name": "displayWidth",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    position_x: float | None = field(
        default=None,
        metadata={
            "name": "positionX",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    position_y: float | None = field(
        default=None,
        metadata={
            "name": "positionY",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )
    display_geometry_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_displayGeometryExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/vms",
        },
    )

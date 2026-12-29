from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_color_mode import StColorMode
from ooxml.models.st_ext import StExt
from ooxml.models.st_extrusion_plane import StExtrusionPlane
from ooxml.models.st_extrusion_render import StExtrusionRender
from ooxml.models.st_extrusion_type import StExtrusionType
from ooxml.models.st_true_false import StTrueFalse

__NAMESPACE__ = "urn:schemas-microsoft-com:office:office"


@dataclass(kw_only=True)
class CtExtrusion:
    class Meta:
        name = "CT_Extrusion"

    ext: StExt | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "urn:schemas-microsoft-com:vml",
        },
    )
    on: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    type_value: StExtrusionType = field(
        default=StExtrusionType.PARALLEL,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    render: StExtrusionRender = field(
        default=StExtrusionRender.SOLID,
        metadata={
            "type": "Attribute",
        },
    )
    viewpointorigin: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    viewpoint: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    plane: StExtrusionPlane = field(
        default=StExtrusionPlane.XY,
        metadata={
            "type": "Attribute",
        },
    )
    skewangle: float | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    skewamt: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    foredepth: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    backdepth: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    orientation: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    orientationangle: float | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    lockrotationcenter: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    autorotationcenter: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    rotationcenter: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    rotationangle: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    colormode: StColorMode | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    color: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    shininess: float | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    specularity: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    diffusity: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    metal: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    edge: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    facet: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    lightface: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    brightness: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    lightposition: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    lightlevel: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    lightharsh: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    lightposition2: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    lightlevel2: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    lightharsh2: StTrueFalse | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )

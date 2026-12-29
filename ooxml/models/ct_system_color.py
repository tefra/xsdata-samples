from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_angle import CtAngle
from ooxml.models.ct_complement_transform import CtComplementTransform
from ooxml.models.ct_fixed_percentage import CtFixedPercentage
from ooxml.models.ct_gamma_transform import CtGammaTransform
from ooxml.models.ct_grayscale_transform import CtGrayscaleTransform
from ooxml.models.ct_inverse_gamma_transform import CtInverseGammaTransform
from ooxml.models.ct_inverse_transform import CtInverseTransform
from ooxml.models.ct_percentage import CtPercentage
from ooxml.models.ct_positive_fixed_angle import CtPositiveFixedAngle
from ooxml.models.ct_positive_fixed_percentage import CtPositiveFixedPercentage
from ooxml.models.ct_positive_percentage import CtPositivePercentage
from ooxml.models.st_system_color_val import StSystemColorVal

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtSystemColor:
    class Meta:
        name = "CT_SystemColor"

    choice: list[
        CtSystemColor.Tint
        | CtSystemColor.Shade
        | CtComplementTransform
        | CtInverseTransform
        | CtGrayscaleTransform
        | CtSystemColor.Alpha
        | CtFixedPercentage
        | CtSystemColor.AlphaMod
        | CtPositiveFixedAngle
        | CtAngle
        | CtSystemColor.HueMod
        | CtSystemColor.Sat
        | CtSystemColor.SatOff
        | CtSystemColor.SatMod
        | CtSystemColor.Lum
        | CtSystemColor.LumOff
        | CtSystemColor.LumMod
        | CtSystemColor.Red
        | CtSystemColor.RedOff
        | CtSystemColor.RedMod
        | CtSystemColor.Green
        | CtSystemColor.GreenOff
        | CtSystemColor.GreenMod
        | CtSystemColor.Blue
        | CtSystemColor.BlueOff
        | CtSystemColor.BlueMod
        | CtGammaTransform
        | CtInverseGammaTransform
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "tint",
                    "type": ForwardRef("CtSystemColor.Tint"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "shade",
                    "type": ForwardRef("CtSystemColor.Shade"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "comp",
                    "type": CtComplementTransform,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "inv",
                    "type": CtInverseTransform,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "gray",
                    "type": CtGrayscaleTransform,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alpha",
                    "type": ForwardRef("CtSystemColor.Alpha"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaOff",
                    "type": CtFixedPercentage,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaMod",
                    "type": ForwardRef("CtSystemColor.AlphaMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "hue",
                    "type": CtPositiveFixedAngle,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "hueOff",
                    "type": CtAngle,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "hueMod",
                    "type": ForwardRef("CtSystemColor.HueMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "sat",
                    "type": ForwardRef("CtSystemColor.Sat"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "satOff",
                    "type": ForwardRef("CtSystemColor.SatOff"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "satMod",
                    "type": ForwardRef("CtSystemColor.SatMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "lum",
                    "type": ForwardRef("CtSystemColor.Lum"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "lumOff",
                    "type": ForwardRef("CtSystemColor.LumOff"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "lumMod",
                    "type": ForwardRef("CtSystemColor.LumMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "red",
                    "type": ForwardRef("CtSystemColor.Red"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "redOff",
                    "type": ForwardRef("CtSystemColor.RedOff"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "redMod",
                    "type": ForwardRef("CtSystemColor.RedMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "green",
                    "type": ForwardRef("CtSystemColor.Green"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "greenOff",
                    "type": ForwardRef("CtSystemColor.GreenOff"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "greenMod",
                    "type": ForwardRef("CtSystemColor.GreenMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "blue",
                    "type": ForwardRef("CtSystemColor.Blue"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "blueOff",
                    "type": ForwardRef("CtSystemColor.BlueOff"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "blueMod",
                    "type": ForwardRef("CtSystemColor.BlueMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "gamma",
                    "type": CtGammaTransform,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "invGamma",
                    "type": CtInverseGammaTransform,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
    val: StSystemColorVal = field(
        metadata={
            "type": "Attribute",
        }
    )
    last_clr: bytes | None = field(
        default=None,
        metadata={
            "name": "lastClr",
            "type": "Attribute",
            "length": 3,
            "format": "base16",
        },
    )

    @dataclass(kw_only=True)
    class Tint(CtPositiveFixedPercentage):
        pass

    @dataclass(kw_only=True)
    class Shade(CtPositiveFixedPercentage):
        pass

    @dataclass(kw_only=True)
    class Alpha(CtPositiveFixedPercentage):
        pass

    @dataclass(kw_only=True)
    class AlphaMod(CtPositivePercentage):
        pass

    @dataclass(kw_only=True)
    class HueMod(CtPositivePercentage):
        pass

    @dataclass(kw_only=True)
    class Sat(CtPercentage):
        pass

    @dataclass(kw_only=True)
    class SatOff(CtPercentage):
        pass

    @dataclass(kw_only=True)
    class SatMod(CtPercentage):
        pass

    @dataclass(kw_only=True)
    class Lum(CtPercentage):
        pass

    @dataclass(kw_only=True)
    class LumOff(CtPercentage):
        pass

    @dataclass(kw_only=True)
    class LumMod(CtPercentage):
        pass

    @dataclass(kw_only=True)
    class Red(CtPercentage):
        pass

    @dataclass(kw_only=True)
    class RedOff(CtPercentage):
        pass

    @dataclass(kw_only=True)
    class RedMod(CtPercentage):
        pass

    @dataclass(kw_only=True)
    class Green(CtPercentage):
        pass

    @dataclass(kw_only=True)
    class GreenOff(CtPercentage):
        pass

    @dataclass(kw_only=True)
    class GreenMod(CtPercentage):
        pass

    @dataclass(kw_only=True)
    class Blue(CtPercentage):
        pass

    @dataclass(kw_only=True)
    class BlueOff(CtPercentage):
        pass

    @dataclass(kw_only=True)
    class BlueMod(CtPercentage):
        pass

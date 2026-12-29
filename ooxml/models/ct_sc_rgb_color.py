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

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtScRgbColor:
    class Meta:
        name = "CT_ScRgbColor"

    choice: list[
        CtScRgbColor.Tint
        | CtScRgbColor.Shade
        | CtComplementTransform
        | CtInverseTransform
        | CtGrayscaleTransform
        | CtScRgbColor.Alpha
        | CtFixedPercentage
        | CtScRgbColor.AlphaMod
        | CtPositiveFixedAngle
        | CtAngle
        | CtScRgbColor.HueMod
        | CtScRgbColor.Sat
        | CtScRgbColor.SatOff
        | CtScRgbColor.SatMod
        | CtScRgbColor.Lum
        | CtScRgbColor.LumOff
        | CtScRgbColor.LumMod
        | CtScRgbColor.Red
        | CtScRgbColor.RedOff
        | CtScRgbColor.RedMod
        | CtScRgbColor.Green
        | CtScRgbColor.GreenOff
        | CtScRgbColor.GreenMod
        | CtScRgbColor.Blue
        | CtScRgbColor.BlueOff
        | CtScRgbColor.BlueMod
        | CtGammaTransform
        | CtInverseGammaTransform
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "tint",
                    "type": ForwardRef("CtScRgbColor.Tint"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "shade",
                    "type": ForwardRef("CtScRgbColor.Shade"),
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
                    "type": ForwardRef("CtScRgbColor.Alpha"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaOff",
                    "type": CtFixedPercentage,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaMod",
                    "type": ForwardRef("CtScRgbColor.AlphaMod"),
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
                    "type": ForwardRef("CtScRgbColor.HueMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "sat",
                    "type": ForwardRef("CtScRgbColor.Sat"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "satOff",
                    "type": ForwardRef("CtScRgbColor.SatOff"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "satMod",
                    "type": ForwardRef("CtScRgbColor.SatMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "lum",
                    "type": ForwardRef("CtScRgbColor.Lum"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "lumOff",
                    "type": ForwardRef("CtScRgbColor.LumOff"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "lumMod",
                    "type": ForwardRef("CtScRgbColor.LumMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "red",
                    "type": ForwardRef("CtScRgbColor.Red"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "redOff",
                    "type": ForwardRef("CtScRgbColor.RedOff"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "redMod",
                    "type": ForwardRef("CtScRgbColor.RedMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "green",
                    "type": ForwardRef("CtScRgbColor.Green"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "greenOff",
                    "type": ForwardRef("CtScRgbColor.GreenOff"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "greenMod",
                    "type": ForwardRef("CtScRgbColor.GreenMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "blue",
                    "type": ForwardRef("CtScRgbColor.Blue"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "blueOff",
                    "type": ForwardRef("CtScRgbColor.BlueOff"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "blueMod",
                    "type": ForwardRef("CtScRgbColor.BlueMod"),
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
    r: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
    g: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
    b: int | str = field(
        metadata={
            "type": "Attribute",
        }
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

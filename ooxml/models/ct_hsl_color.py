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
class CtHslColor:
    class Meta:
        name = "CT_HslColor"

    choice: list[
        CtHslColor.Tint
        | CtHslColor.Shade
        | CtComplementTransform
        | CtInverseTransform
        | CtGrayscaleTransform
        | CtHslColor.Alpha
        | CtFixedPercentage
        | CtHslColor.AlphaMod
        | CtPositiveFixedAngle
        | CtAngle
        | CtHslColor.HueMod
        | CtHslColor.Sat
        | CtHslColor.SatOff
        | CtHslColor.SatMod
        | CtHslColor.Lum
        | CtHslColor.LumOff
        | CtHslColor.LumMod
        | CtHslColor.Red
        | CtHslColor.RedOff
        | CtHslColor.RedMod
        | CtHslColor.Green
        | CtHslColor.GreenOff
        | CtHslColor.GreenMod
        | CtHslColor.Blue
        | CtHslColor.BlueOff
        | CtHslColor.BlueMod
        | CtGammaTransform
        | CtInverseGammaTransform
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "tint",
                    "type": ForwardRef("CtHslColor.Tint"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "shade",
                    "type": ForwardRef("CtHslColor.Shade"),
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
                    "type": ForwardRef("CtHslColor.Alpha"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaOff",
                    "type": CtFixedPercentage,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaMod",
                    "type": ForwardRef("CtHslColor.AlphaMod"),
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
                    "type": ForwardRef("CtHslColor.HueMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "sat",
                    "type": ForwardRef("CtHslColor.Sat"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "satOff",
                    "type": ForwardRef("CtHslColor.SatOff"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "satMod",
                    "type": ForwardRef("CtHslColor.SatMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "lum",
                    "type": ForwardRef("CtHslColor.Lum"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "lumOff",
                    "type": ForwardRef("CtHslColor.LumOff"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "lumMod",
                    "type": ForwardRef("CtHslColor.LumMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "red",
                    "type": ForwardRef("CtHslColor.Red"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "redOff",
                    "type": ForwardRef("CtHslColor.RedOff"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "redMod",
                    "type": ForwardRef("CtHslColor.RedMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "green",
                    "type": ForwardRef("CtHslColor.Green"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "greenOff",
                    "type": ForwardRef("CtHslColor.GreenOff"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "greenMod",
                    "type": ForwardRef("CtHslColor.GreenMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "blue",
                    "type": ForwardRef("CtHslColor.Blue"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "blueOff",
                    "type": ForwardRef("CtHslColor.BlueOff"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "blueMod",
                    "type": ForwardRef("CtHslColor.BlueMod"),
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
    hue_attribute: int = field(
        metadata={
            "name": "hue",
            "type": "Attribute",
            "min_inclusive": 0,
            "max_exclusive": 21600000,
        }
    )
    sat_attribute: int | str = field(
        metadata={
            "name": "sat",
            "type": "Attribute",
        }
    )
    lum_attribute: int | str = field(
        metadata={
            "name": "lum",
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

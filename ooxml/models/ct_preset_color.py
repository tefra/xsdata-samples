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
from ooxml.models.st_preset_color_val import StPresetColorVal

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtPresetColor:
    class Meta:
        name = "CT_PresetColor"

    choice: list[
        CtPresetColor.Tint
        | CtPresetColor.Shade
        | CtComplementTransform
        | CtInverseTransform
        | CtGrayscaleTransform
        | CtPresetColor.Alpha
        | CtFixedPercentage
        | CtPresetColor.AlphaMod
        | CtPositiveFixedAngle
        | CtAngle
        | CtPresetColor.HueMod
        | CtPresetColor.Sat
        | CtPresetColor.SatOff
        | CtPresetColor.SatMod
        | CtPresetColor.Lum
        | CtPresetColor.LumOff
        | CtPresetColor.LumMod
        | CtPresetColor.Red
        | CtPresetColor.RedOff
        | CtPresetColor.RedMod
        | CtPresetColor.Green
        | CtPresetColor.GreenOff
        | CtPresetColor.GreenMod
        | CtPresetColor.Blue
        | CtPresetColor.BlueOff
        | CtPresetColor.BlueMod
        | CtGammaTransform
        | CtInverseGammaTransform
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "tint",
                    "type": ForwardRef("CtPresetColor.Tint"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "shade",
                    "type": ForwardRef("CtPresetColor.Shade"),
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
                    "type": ForwardRef("CtPresetColor.Alpha"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaOff",
                    "type": CtFixedPercentage,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "alphaMod",
                    "type": ForwardRef("CtPresetColor.AlphaMod"),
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
                    "type": ForwardRef("CtPresetColor.HueMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "sat",
                    "type": ForwardRef("CtPresetColor.Sat"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "satOff",
                    "type": ForwardRef("CtPresetColor.SatOff"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "satMod",
                    "type": ForwardRef("CtPresetColor.SatMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "lum",
                    "type": ForwardRef("CtPresetColor.Lum"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "lumOff",
                    "type": ForwardRef("CtPresetColor.LumOff"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "lumMod",
                    "type": ForwardRef("CtPresetColor.LumMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "red",
                    "type": ForwardRef("CtPresetColor.Red"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "redOff",
                    "type": ForwardRef("CtPresetColor.RedOff"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "redMod",
                    "type": ForwardRef("CtPresetColor.RedMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "green",
                    "type": ForwardRef("CtPresetColor.Green"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "greenOff",
                    "type": ForwardRef("CtPresetColor.GreenOff"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "greenMod",
                    "type": ForwardRef("CtPresetColor.GreenMod"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "blue",
                    "type": ForwardRef("CtPresetColor.Blue"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "blueOff",
                    "type": ForwardRef("CtPresetColor.BlueOff"),
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "blueMod",
                    "type": ForwardRef("CtPresetColor.BlueMod"),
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
    val: StPresetColorVal = field(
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

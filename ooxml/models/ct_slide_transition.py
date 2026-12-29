from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_corner_direction_transition import (
    CtCornerDirectionTransition,
)
from ooxml.models.ct_eight_direction_transition import (
    CtEightDirectionTransition,
)
from ooxml.models.ct_empty_2 import CtEmpty2
from ooxml.models.ct_extension_list_modify import CtExtensionListModify
from ooxml.models.ct_in_out_transition import CtInOutTransition
from ooxml.models.ct_optional_black_transition import CtOptionalBlackTransition
from ooxml.models.ct_orientation_transition import CtOrientationTransition
from ooxml.models.ct_side_direction_transition import CtSideDirectionTransition
from ooxml.models.ct_split_transition import CtSplitTransition
from ooxml.models.ct_transition_sound_action import CtTransitionSoundAction
from ooxml.models.ct_wheel_transition import CtWheelTransition
from ooxml.models.st_transition_speed import StTransitionSpeed

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtSlideTransition:
    class Meta:
        name = "CT_SlideTransition"

    choice: (
        CtSlideTransition.Blinds
        | CtSlideTransition.Checker
        | CtSlideTransition.Circle
        | CtSlideTransition.Dissolve
        | CtSlideTransition.Comb
        | CtSlideTransition.Cover
        | CtSlideTransition.Cut
        | CtSlideTransition.Diamond
        | CtSlideTransition.Fade
        | CtSlideTransition.Newsflash
        | CtSlideTransition.Plus
        | CtSlideTransition.Pull
        | CtSlideTransition.Push
        | CtSlideTransition.Random
        | CtSlideTransition.RandomBar
        | CtSplitTransition
        | CtCornerDirectionTransition
        | CtSlideTransition.Wedge
        | CtWheelTransition
        | CtSlideTransition.Wipe
        | CtInOutTransition
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "blinds",
                    "type": ForwardRef("CtSlideTransition.Blinds"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "checker",
                    "type": ForwardRef("CtSlideTransition.Checker"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "circle",
                    "type": ForwardRef("CtSlideTransition.Circle"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "dissolve",
                    "type": ForwardRef("CtSlideTransition.Dissolve"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "comb",
                    "type": ForwardRef("CtSlideTransition.Comb"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "cover",
                    "type": ForwardRef("CtSlideTransition.Cover"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "cut",
                    "type": ForwardRef("CtSlideTransition.Cut"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "diamond",
                    "type": ForwardRef("CtSlideTransition.Diamond"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "fade",
                    "type": ForwardRef("CtSlideTransition.Fade"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "newsflash",
                    "type": ForwardRef("CtSlideTransition.Newsflash"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "plus",
                    "type": ForwardRef("CtSlideTransition.Plus"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "pull",
                    "type": ForwardRef("CtSlideTransition.Pull"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "push",
                    "type": ForwardRef("CtSlideTransition.Push"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "random",
                    "type": ForwardRef("CtSlideTransition.Random"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "randomBar",
                    "type": ForwardRef("CtSlideTransition.RandomBar"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "split",
                    "type": CtSplitTransition,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "strips",
                    "type": CtCornerDirectionTransition,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "wedge",
                    "type": ForwardRef("CtSlideTransition.Wedge"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "wheel",
                    "type": CtWheelTransition,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "wipe",
                    "type": ForwardRef("CtSlideTransition.Wipe"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "zoom",
                    "type": CtInOutTransition,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
            ),
        },
    )
    snd_ac: CtTransitionSoundAction | None = field(
        default=None,
        metadata={
            "name": "sndAc",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    ext_lst: CtExtensionListModify | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    spd: StTransitionSpeed = field(
        default=StTransitionSpeed.FAST,
        metadata={
            "type": "Attribute",
        },
    )
    adv_click: bool = field(
        default=True,
        metadata={
            "name": "advClick",
            "type": "Attribute",
        },
    )
    adv_tm: int | None = field(
        default=None,
        metadata={
            "name": "advTm",
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class Blinds(CtOrientationTransition):
        pass

    @dataclass(kw_only=True)
    class Checker(CtOrientationTransition):
        pass

    @dataclass(kw_only=True)
    class Circle(CtEmpty2):
        pass

    @dataclass(kw_only=True)
    class Dissolve(CtEmpty2):
        pass

    @dataclass(kw_only=True)
    class Comb(CtOrientationTransition):
        pass

    @dataclass(kw_only=True)
    class Cover(CtEightDirectionTransition):
        pass

    @dataclass(kw_only=True)
    class Cut(CtOptionalBlackTransition):
        pass

    @dataclass(kw_only=True)
    class Diamond(CtEmpty2):
        pass

    @dataclass(kw_only=True)
    class Fade(CtOptionalBlackTransition):
        pass

    @dataclass(kw_only=True)
    class Newsflash(CtEmpty2):
        pass

    @dataclass(kw_only=True)
    class Plus(CtEmpty2):
        pass

    @dataclass(kw_only=True)
    class Pull(CtEightDirectionTransition):
        pass

    @dataclass(kw_only=True)
    class Push(CtSideDirectionTransition):
        pass

    @dataclass(kw_only=True)
    class Random(CtEmpty2):
        pass

    @dataclass(kw_only=True)
    class RandomBar(CtOrientationTransition):
        pass

    @dataclass(kw_only=True)
    class Wedge(CtEmpty2):
        pass

    @dataclass(kw_only=True)
    class Wipe(CtSideDirectionTransition):
        pass

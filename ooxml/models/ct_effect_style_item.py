from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_blip import CtEffectContainer
from ooxml.models.ct_effect_list import CtEffectList
from ooxml.models.ct_scene3_d import CtScene3D
from ooxml.models.ct_shape3_d import CtShape3D

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtEffectStyleItem:
    class Meta:
        name = "CT_EffectStyleItem"

    effect_lst_or_effect_dag: CtEffectList | CtEffectContainer = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "effectLst",
                    "type": CtEffectList,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "effectDag",
                    "type": CtEffectContainer,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        }
    )
    scene3d: CtScene3D | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    sp3d: CtShape3D | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )

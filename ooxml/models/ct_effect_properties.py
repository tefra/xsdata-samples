from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_blip import CtEffectContainer
from ooxml.models.ct_effect_list import CtEffectList

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtEffectProperties:
    class Meta:
        name = "CT_EffectProperties"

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

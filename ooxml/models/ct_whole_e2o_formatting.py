from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_blip import CtEffectContainer
from ooxml.models.ct_effect_list import CtEffectList
from ooxml.models.ct_line_properties import CtLineProperties

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtWholeE2OFormatting:
    class Meta:
        name = "CT_WholeE2oFormatting"

    ln: CtLineProperties | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    effect_lst_or_effect_dag: CtEffectList | CtEffectContainer | None = field(
        default=None,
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
        },
    )

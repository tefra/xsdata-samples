from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_animation_element_choice import CtAnimationElementChoice
from ooxml.models.ct_empty_2 import CtEmpty2
from ooxml.models.ct_tlole_chart_target_element import (
    CtTloleChartTargetElement,
)
from ooxml.models.ct_tlsub_shape_id import CtTlsubShapeId
from ooxml.models.ct_tltext_target_element import CtTltextTargetElement

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTlshapeTargetElement:
    class Meta:
        name = "CT_TLShapeTargetElement"

    choice: (
        CtEmpty2
        | CtTlsubShapeId
        | CtTloleChartTargetElement
        | CtTltextTargetElement
        | CtAnimationElementChoice
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "bg",
                    "type": CtEmpty2,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "subSp",
                    "type": CtTlsubShapeId,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "oleChartEl",
                    "type": CtTloleChartTargetElement,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "txEl",
                    "type": CtTltextTargetElement,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "graphicEl",
                    "type": CtAnimationElementChoice,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
            ),
        },
    )
    spid: int = field(
        metadata={
            "type": "Attribute",
        }
    )

from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tlbuild_diagram import CtTlbuildDiagram
from ooxml.models.ct_tlbuild_paragraph import CtTlbuildParagraph
from ooxml.models.ct_tlgraphical_object_build import CtTlgraphicalObjectBuild
from ooxml.models.ct_tlole_build_chart import CtTloleBuildChart

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtBuildList:
    class Meta:
        name = "CT_BuildList"

    choice: list[
        CtTlbuildParagraph
        | CtTlbuildDiagram
        | CtTloleBuildChart
        | CtTlgraphicalObjectBuild
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "bldP",
                    "type": CtTlbuildParagraph,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "bldDgm",
                    "type": CtTlbuildDiagram,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "bldOleChart",
                    "type": CtTloleBuildChart,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "bldGraphic",
                    "type": CtTlgraphicalObjectBuild,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
            ),
            "min_occurs": 1,
        },
    )

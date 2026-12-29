from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_connector_3 import CtConnector3
from ooxml.models.ct_extension_list_modify import CtExtensionListModify
from ooxml.models.ct_graphical_object_frame_2 import CtGraphicalObjectFrame2
from ooxml.models.ct_group_shape_non_visual_3 import CtGroupShapeNonVisual3
from ooxml.models.ct_group_shape_properties import CtGroupShapeProperties
from ooxml.models.ct_picture_5 import CtPicture5
from ooxml.models.ct_rel_3 import CtRel3
from ooxml.models.ct_shape_5 import CtShape5

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtGroupShape3:
    class Meta:
        name = "CT_GroupShape"

    nv_grp_sp_pr: CtGroupShapeNonVisual3 = field(
        metadata={
            "name": "nvGrpSpPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    grp_sp_pr: CtGroupShapeProperties = field(
        metadata={
            "name": "grpSpPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    choice: list[
        CtShape5
        | CtGroupShape3
        | CtGraphicalObjectFrame2
        | CtConnector3
        | CtPicture5
        | CtRel3
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "sp",
                    "type": CtShape5,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "grpSp",
                    "type": ForwardRef("CtGroupShape3"),
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "graphicFrame",
                    "type": CtGraphicalObjectFrame2,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "cxnSp",
                    "type": CtConnector3,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "pic",
                    "type": CtPicture5,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "contentPart",
                    "type": CtRel3,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
            ),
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

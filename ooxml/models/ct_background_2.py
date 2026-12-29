from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_background_properties import CtBackgroundProperties
from ooxml.models.ct_style_matrix_reference import CtStyleMatrixReference
from ooxml.models.st_black_white_mode import StBlackWhiteMode

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtBackground2:
    class Meta:
        name = "CT_Background"

    bg_pr_or_bg_ref: CtBackgroundProperties | CtStyleMatrixReference = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "bgPr",
                    "type": CtBackgroundProperties,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "bgRef",
                    "type": CtStyleMatrixReference,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
            ),
        }
    )
    bw_mode: StBlackWhiteMode = field(
        default=StBlackWhiteMode.WHITE,
        metadata={
            "name": "bwMode",
            "type": "Attribute",
        },
    )

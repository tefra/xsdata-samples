from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_extension_list_2 import CtExtensionList2
from ooxml.models.ct_normal_view_properties import CtNormalViewProperties
from ooxml.models.ct_notes_text_view_properties import (
    CtNotesTextViewProperties,
)
from ooxml.models.ct_notes_view_properties import CtNotesViewProperties
from ooxml.models.ct_outline_view_properties import CtOutlineViewProperties
from ooxml.models.ct_positive_size2_d import CtPositiveSize2D
from ooxml.models.ct_slide_sorter_view_properties import (
    CtSlideSorterViewProperties,
)
from ooxml.models.ct_slide_view_properties import CtSlideViewProperties
from ooxml.models.st_view_type import StViewType

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtViewProperties:
    class Meta:
        name = "CT_ViewProperties"

    normal_view_pr: CtNormalViewProperties | None = field(
        default=None,
        metadata={
            "name": "normalViewPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    slide_view_pr: CtSlideViewProperties | None = field(
        default=None,
        metadata={
            "name": "slideViewPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    outline_view_pr: CtOutlineViewProperties | None = field(
        default=None,
        metadata={
            "name": "outlineViewPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    notes_text_view_pr: CtNotesTextViewProperties | None = field(
        default=None,
        metadata={
            "name": "notesTextViewPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    sorter_view_pr: CtSlideSorterViewProperties | None = field(
        default=None,
        metadata={
            "name": "sorterViewPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    notes_view_pr: CtNotesViewProperties | None = field(
        default=None,
        metadata={
            "name": "notesViewPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    grid_spacing: CtPositiveSize2D | None = field(
        default=None,
        metadata={
            "name": "gridSpacing",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    ext_lst: CtExtensionList2 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    last_view: StViewType = field(
        default=StViewType.SLD_VIEW,
        metadata={
            "name": "lastView",
            "type": "Attribute",
        },
    )
    show_comments: bool = field(
        default=True,
        metadata={
            "name": "showComments",
            "type": "Attribute",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_color_mru_1 import CtColorMru1
from ooxml.models.ct_extension_list_2 import CtExtensionList2
from ooxml.models.ct_html_publish_properties import CtHtmlPublishProperties
from ooxml.models.ct_print_properties import CtPrintProperties
from ooxml.models.ct_show_properties import CtShowProperties
from ooxml.models.ct_web_properties import CtWebProperties

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtPresentationProperties:
    class Meta:
        name = "CT_PresentationProperties"

    html_pub_pr: CtHtmlPublishProperties | None = field(
        default=None,
        metadata={
            "name": "htmlPubPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    web_pr: CtWebProperties | None = field(
        default=None,
        metadata={
            "name": "webPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    prn_pr: CtPrintProperties | None = field(
        default=None,
        metadata={
            "name": "prnPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    show_pr: CtShowProperties | None = field(
        default=None,
        metadata={
            "name": "showPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    clr_mru: CtColorMru1 | None = field(
        default=None,
        metadata={
            "name": "clrMru",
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

from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_div import CtDivs
from ooxml.models.ct_frameset import CtFrameset
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_optimize_for_browser import CtOptimizeForBrowser
from ooxml.models.ct_string_2 import CtString2
from ooxml.models.ct_target_screen_sz import CtTargetScreenSz

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtWebSettings:
    class Meta:
        name = "CT_WebSettings"

    frameset: CtFrameset | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    divs: CtDivs | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    encoding: CtString2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    optimize_for_browser: CtOptimizeForBrowser | None = field(
        default=None,
        metadata={
            "name": "optimizeForBrowser",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    rely_on_vml: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "relyOnVML",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    allow_png: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "allowPNG",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_rely_on_css: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotRelyOnCSS",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_save_as_single_file: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotSaveAsSingleFile",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_organize_in_folder: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotOrganizeInFolder",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    do_not_use_long_file_names: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "doNotUseLongFileNames",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    pixels_per_inch: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "name": "pixelsPerInch",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    target_screen_sz: CtTargetScreenSz | None = field(
        default=None,
        metadata={
            "name": "targetScreenSz",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    save_smart_tags_as_xml: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "saveSmartTagsAsXml",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )

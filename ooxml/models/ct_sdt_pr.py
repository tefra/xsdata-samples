from __future__ import annotations

from dataclasses import dataclass, field
from typing import ForwardRef

from ooxml.models.ct_data_binding_1 import CtDataBinding1
from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_empty_1 import CtEmpty1
from ooxml.models.ct_lock_1 import CtLock1
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_placeholder_1 import CtPlaceholder1
from ooxml.models.ct_rpr_2 import CtRpr2
from ooxml.models.ct_sdt_combo_box import CtSdtComboBox
from ooxml.models.ct_sdt_date import CtSdtDate
from ooxml.models.ct_sdt_doc_part import CtSdtDocPart
from ooxml.models.ct_sdt_drop_down_list import CtSdtDropDownList
from ooxml.models.ct_sdt_text import CtSdtText
from ooxml.models.ct_string_2 import CtString2
from ooxml.models.ct_unsigned_decimal_number import CtUnsignedDecimalNumber

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtSdtPr:
    class Meta:
        name = "CT_SdtPr"

    r_pr: CtRpr2 | None = field(
        default=None,
        metadata={
            "name": "rPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    alias: CtString2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tag: CtString2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    id: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    lock: CtLock1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    placeholder: CtPlaceholder1 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    temporary: CtOnOff2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    showing_plc_hdr: CtOnOff2 | None = field(
        default=None,
        metadata={
            "name": "showingPlcHdr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    data_binding: CtDataBinding1 | None = field(
        default=None,
        metadata={
            "name": "dataBinding",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    label: CtDecimalNumber | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    tab_index: CtUnsignedDecimalNumber | None = field(
        default=None,
        metadata={
            "name": "tabIndex",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    choice: (
        CtSdtPr.Equation
        | CtSdtComboBox
        | CtSdtDate
        | CtSdtPr.DocPartObj
        | CtSdtPr.DocPartList
        | CtSdtDropDownList
        | CtSdtPr.Picture
        | CtSdtPr.RichText
        | CtSdtText
        | CtSdtPr.Citation
        | CtSdtPr.Group
        | CtSdtPr.Bibliography
        | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "equation",
                    "type": ForwardRef("CtSdtPr.Equation"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "comboBox",
                    "type": CtSdtComboBox,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "date",
                    "type": CtSdtDate,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "docPartObj",
                    "type": ForwardRef("CtSdtPr.DocPartObj"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "docPartList",
                    "type": ForwardRef("CtSdtPr.DocPartList"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "dropDownList",
                    "type": CtSdtDropDownList,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "picture",
                    "type": ForwardRef("CtSdtPr.Picture"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "richText",
                    "type": ForwardRef("CtSdtPr.RichText"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "text",
                    "type": CtSdtText,
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "citation",
                    "type": ForwardRef("CtSdtPr.Citation"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "group",
                    "type": ForwardRef("CtSdtPr.Group"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
                {
                    "name": "bibliography",
                    "type": ForwardRef("CtSdtPr.Bibliography"),
                    "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
                },
            ),
        },
    )

    @dataclass(kw_only=True)
    class Equation(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class DocPartObj(CtSdtDocPart):
        pass

    @dataclass(kw_only=True)
    class DocPartList(CtSdtDocPart):
        pass

    @dataclass(kw_only=True)
    class Picture(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class RichText(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class Citation(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class Group(CtEmpty1):
        pass

    @dataclass(kw_only=True)
    class Bibliography(CtEmpty1):
        pass

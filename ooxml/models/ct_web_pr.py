from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tables import CtTables
from ooxml.models.st_html_fmt import StHtmlFmt

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtWebPr:
    class Meta:
        name = "CT_WebPr"

    tables: CtTables | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    xml: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    source_data: bool = field(
        default=False,
        metadata={
            "name": "sourceData",
            "type": "Attribute",
        },
    )
    parse_pre: bool = field(
        default=False,
        metadata={
            "name": "parsePre",
            "type": "Attribute",
        },
    )
    consecutive: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    first_row: bool = field(
        default=False,
        metadata={
            "name": "firstRow",
            "type": "Attribute",
        },
    )
    xl97: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    text_dates: bool = field(
        default=False,
        metadata={
            "name": "textDates",
            "type": "Attribute",
        },
    )
    xl2000: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    url: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    post: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    html_tables: bool = field(
        default=False,
        metadata={
            "name": "htmlTables",
            "type": "Attribute",
        },
    )
    html_format: StHtmlFmt = field(
        default=StHtmlFmt.NONE,
        metadata={
            "name": "htmlFormat",
            "type": "Attribute",
        },
    )
    edit_page: str | None = field(
        default=None,
        metadata={
            "name": "editPage",
            "type": "Attribute",
        },
    )

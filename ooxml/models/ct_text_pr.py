from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_text_fields import CtTextFields
from ooxml.models.st_file_type import StFileType
from ooxml.models.st_qualifier import StQualifier

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtTextPr:
    class Meta:
        name = "CT_TextPr"

    text_fields: CtTextFields | None = field(
        default=None,
        metadata={
            "name": "textFields",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    prompt: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    file_type: StFileType = field(
        default=StFileType.WIN,
        metadata={
            "name": "fileType",
            "type": "Attribute",
        },
    )
    code_page: int = field(
        default=1252,
        metadata={
            "name": "codePage",
            "type": "Attribute",
        },
    )
    character_set: str | None = field(
        default=None,
        metadata={
            "name": "characterSet",
            "type": "Attribute",
        },
    )
    first_row: int = field(
        default=1,
        metadata={
            "name": "firstRow",
            "type": "Attribute",
        },
    )
    source_file: str | None = field(
        default=None,
        metadata={
            "name": "sourceFile",
            "type": "Attribute",
        },
    )
    delimited: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    decimal: str = field(
        default=".",
        metadata={
            "type": "Attribute",
        },
    )
    thousands: str = field(
        default=",",
        metadata={
            "type": "Attribute",
        },
    )
    tab: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
    space: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    comma: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    semicolon: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    consecutive: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    qualifier: StQualifier = field(
        default=StQualifier.DOUBLE_QUOTE,
        metadata={
            "type": "Attribute",
        },
    )
    delimiter: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )

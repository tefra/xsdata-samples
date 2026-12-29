from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_orientation_2 import StOrientation2

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCsPageSetup:
    class Meta:
        name = "CT_CsPageSetup"

    paper_size: int = field(
        default=1,
        metadata={
            "name": "paperSize",
            "type": "Attribute",
        },
    )
    paper_height: str | None = field(
        default=None,
        metadata={
            "name": "paperHeight",
            "type": "Attribute",
            "pattern": r"^(?:[0-9]+(\.[0-9]+)?(mm|cm|in|pt|pc|pi))$",
        },
    )
    paper_width: str | None = field(
        default=None,
        metadata={
            "name": "paperWidth",
            "type": "Attribute",
            "pattern": r"^(?:[0-9]+(\.[0-9]+)?(mm|cm|in|pt|pc|pi))$",
        },
    )
    first_page_number: int = field(
        default=1,
        metadata={
            "name": "firstPageNumber",
            "type": "Attribute",
        },
    )
    orientation: StOrientation2 = field(
        default=StOrientation2.DEFAULT,
        metadata={
            "type": "Attribute",
        },
    )
    use_printer_defaults: bool = field(
        default=True,
        metadata={
            "name": "usePrinterDefaults",
            "type": "Attribute",
        },
    )
    black_and_white: bool = field(
        default=False,
        metadata={
            "name": "blackAndWhite",
            "type": "Attribute",
        },
    )
    draft: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    use_first_page_number: bool = field(
        default=False,
        metadata={
            "name": "useFirstPageNumber",
            "type": "Attribute",
        },
    )
    horizontal_dpi: int = field(
        default=600,
        metadata={
            "name": "horizontalDpi",
            "type": "Attribute",
        },
    )
    vertical_dpi: int = field(
        default=600,
        metadata={
            "name": "verticalDpi",
            "type": "Attribute",
        },
    )
    copies: int = field(
        default=1,
        metadata={
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )

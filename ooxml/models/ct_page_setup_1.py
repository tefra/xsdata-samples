from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_page_setup_orientation import StPageSetupOrientation

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class CtPageSetup1:
    class Meta:
        name = "CT_PageSetup"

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
    orientation: StPageSetupOrientation = field(
        default=StPageSetupOrientation.DEFAULT,
        metadata={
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

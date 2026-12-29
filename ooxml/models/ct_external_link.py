from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_dde_link import CtDdeLink
from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_external_book import CtExternalBook
from ooxml.models.ct_ole_link import CtOleLink

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtExternalLink:
    class Meta:
        name = "CT_ExternalLink"

    external_book_or_dde_link_or_ole_link: (
        CtExternalBook | CtDdeLink | CtOleLink | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "externalBook",
                    "type": CtExternalBook,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "ddeLink",
                    "type": CtDdeLink,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
                {
                    "name": "oleLink",
                    "type": CtOleLink,
                    "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
                },
            ),
        },
    )
    ext_lst: CtExtensionList3 | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )

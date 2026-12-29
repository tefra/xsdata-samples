from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_reviewed_revisions import CtReviewedRevisions
from ooxml.models.ct_sheet_id_map import CtSheetIdMap

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtRevisionHeader:
    class Meta:
        name = "CT_RevisionHeader"

    sheet_id_map: CtSheetIdMap = field(
        metadata={
            "name": "sheetIdMap",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    reviewed_list: CtReviewedRevisions | None = field(
        default=None,
        metadata={
            "name": "reviewedList",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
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
    guid: str = field(
        metadata={
            "type": "Attribute",
            "pattern": r"^(?:\{[0-9A-F]{8}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{4}-[0-9A-F]{12}\})$",
        }
    )
    date_time: XmlDateTime = field(
        metadata={
            "name": "dateTime",
            "type": "Attribute",
        }
    )
    max_sheet_id: int = field(
        metadata={
            "name": "maxSheetId",
            "type": "Attribute",
        }
    )
    user_name: str = field(
        metadata={
            "name": "userName",
            "type": "Attribute",
        }
    )
    id: str = field(
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        }
    )
    min_rid: int | None = field(
        default=None,
        metadata={
            "name": "minRId",
            "type": "Attribute",
        },
    )
    max_rid: int | None = field(
        default=None,
        metadata={
            "name": "maxRId",
            "type": "Attribute",
        },
    )

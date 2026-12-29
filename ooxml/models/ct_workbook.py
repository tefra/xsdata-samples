from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_book_views import CtBookViews
from ooxml.models.ct_calc_pr import CtCalcPr
from ooxml.models.ct_custom_workbook_views import CtCustomWorkbookViews
from ooxml.models.ct_defined_names import CtDefinedNames
from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_external_references import CtExternalReferences
from ooxml.models.ct_file_recovery_pr import CtFileRecoveryPr
from ooxml.models.ct_file_sharing import CtFileSharing
from ooxml.models.ct_file_version import CtFileVersion
from ooxml.models.ct_function_groups import CtFunctionGroups
from ooxml.models.ct_ole_size import CtOleSize
from ooxml.models.ct_pivot_caches import CtPivotCaches
from ooxml.models.ct_sheets import CtSheets
from ooxml.models.ct_smart_tag_pr_2 import CtSmartTagPr2
from ooxml.models.ct_smart_tag_types import CtSmartTagTypes
from ooxml.models.ct_web_publish_objects import CtWebPublishObjects
from ooxml.models.ct_web_publishing import CtWebPublishing
from ooxml.models.ct_workbook_pr import CtWorkbookPr
from ooxml.models.ct_workbook_protection import CtWorkbookProtection
from ooxml.models.st_conformance_class import StConformanceClass

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtWorkbook:
    class Meta:
        name = "CT_Workbook"

    file_version: CtFileVersion | None = field(
        default=None,
        metadata={
            "name": "fileVersion",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    file_sharing: CtFileSharing | None = field(
        default=None,
        metadata={
            "name": "fileSharing",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    workbook_pr: CtWorkbookPr | None = field(
        default=None,
        metadata={
            "name": "workbookPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    workbook_protection: CtWorkbookProtection | None = field(
        default=None,
        metadata={
            "name": "workbookProtection",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    book_views: CtBookViews | None = field(
        default=None,
        metadata={
            "name": "bookViews",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    sheets: CtSheets = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        }
    )
    function_groups: CtFunctionGroups | None = field(
        default=None,
        metadata={
            "name": "functionGroups",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    external_references: CtExternalReferences | None = field(
        default=None,
        metadata={
            "name": "externalReferences",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    defined_names: CtDefinedNames | None = field(
        default=None,
        metadata={
            "name": "definedNames",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    calc_pr: CtCalcPr | None = field(
        default=None,
        metadata={
            "name": "calcPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    ole_size: CtOleSize | None = field(
        default=None,
        metadata={
            "name": "oleSize",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    custom_workbook_views: CtCustomWorkbookViews | None = field(
        default=None,
        metadata={
            "name": "customWorkbookViews",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    pivot_caches: CtPivotCaches | None = field(
        default=None,
        metadata={
            "name": "pivotCaches",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    smart_tag_pr: CtSmartTagPr2 | None = field(
        default=None,
        metadata={
            "name": "smartTagPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    smart_tag_types: CtSmartTagTypes | None = field(
        default=None,
        metadata={
            "name": "smartTagTypes",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    web_publishing: CtWebPublishing | None = field(
        default=None,
        metadata={
            "name": "webPublishing",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    file_recovery_pr: list[CtFileRecoveryPr] = field(
        default_factory=list,
        metadata={
            "name": "fileRecoveryPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    web_publish_objects: CtWebPublishObjects | None = field(
        default=None,
        metadata={
            "name": "webPublishObjects",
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
    conformance: StConformanceClass | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )

from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_objects import StObjects
from ooxml.models.st_update_links import StUpdateLinks

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtWorkbookPr:
    class Meta:
        name = "CT_WorkbookPr"

    date1904: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    show_objects: StObjects = field(
        default=StObjects.ALL,
        metadata={
            "name": "showObjects",
            "type": "Attribute",
        },
    )
    show_border_unselected_tables: bool = field(
        default=True,
        metadata={
            "name": "showBorderUnselectedTables",
            "type": "Attribute",
        },
    )
    filter_privacy: bool = field(
        default=False,
        metadata={
            "name": "filterPrivacy",
            "type": "Attribute",
        },
    )
    prompted_solutions: bool = field(
        default=False,
        metadata={
            "name": "promptedSolutions",
            "type": "Attribute",
        },
    )
    show_ink_annotation: bool = field(
        default=True,
        metadata={
            "name": "showInkAnnotation",
            "type": "Attribute",
        },
    )
    backup_file: bool = field(
        default=False,
        metadata={
            "name": "backupFile",
            "type": "Attribute",
        },
    )
    save_external_link_values: bool = field(
        default=True,
        metadata={
            "name": "saveExternalLinkValues",
            "type": "Attribute",
        },
    )
    update_links: StUpdateLinks = field(
        default=StUpdateLinks.USER_SET,
        metadata={
            "name": "updateLinks",
            "type": "Attribute",
        },
    )
    code_name: str | None = field(
        default=None,
        metadata={
            "name": "codeName",
            "type": "Attribute",
        },
    )
    hide_pivot_field_list: bool = field(
        default=False,
        metadata={
            "name": "hidePivotFieldList",
            "type": "Attribute",
        },
    )
    show_pivot_chart_filter: bool = field(
        default=False,
        metadata={
            "name": "showPivotChartFilter",
            "type": "Attribute",
        },
    )
    allow_refresh_query: bool = field(
        default=False,
        metadata={
            "name": "allowRefreshQuery",
            "type": "Attribute",
        },
    )
    publish_items: bool = field(
        default=False,
        metadata={
            "name": "publishItems",
            "type": "Attribute",
        },
    )
    check_compatibility: bool = field(
        default=False,
        metadata={
            "name": "checkCompatibility",
            "type": "Attribute",
        },
    )
    auto_compress_pictures: bool = field(
        default=True,
        metadata={
            "name": "autoCompressPictures",
            "type": "Attribute",
        },
    )
    refresh_all_connections: bool = field(
        default=False,
        metadata={
            "name": "refreshAllConnections",
            "type": "Attribute",
        },
    )
    default_theme_version: int | None = field(
        default=None,
        metadata={
            "name": "defaultThemeVersion",
            "type": "Attribute",
        },
    )

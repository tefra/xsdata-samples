from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_db_pr import CtDbPr
from ooxml.models.ct_extension_list_3 import CtExtensionList3
from ooxml.models.ct_olap_pr import CtOlapPr
from ooxml.models.ct_parameters import CtParameters
from ooxml.models.ct_text_pr import CtTextPr
from ooxml.models.ct_web_pr import CtWebPr
from ooxml.models.st_cred_method import StCredMethod

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtConnection2:
    class Meta:
        name = "CT_Connection"

    db_pr: CtDbPr | None = field(
        default=None,
        metadata={
            "name": "dbPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    olap_pr: CtOlapPr | None = field(
        default=None,
        metadata={
            "name": "olapPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    web_pr: CtWebPr | None = field(
        default=None,
        metadata={
            "name": "webPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    text_pr: CtTextPr | None = field(
        default=None,
        metadata={
            "name": "textPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    parameters: CtParameters | None = field(
        default=None,
        metadata={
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
    id: int = field(
        metadata={
            "type": "Attribute",
        }
    )
    source_file: str | None = field(
        default=None,
        metadata={
            "name": "sourceFile",
            "type": "Attribute",
        },
    )
    odc_file: str | None = field(
        default=None,
        metadata={
            "name": "odcFile",
            "type": "Attribute",
        },
    )
    keep_alive: bool = field(
        default=False,
        metadata={
            "name": "keepAlive",
            "type": "Attribute",
        },
    )
    interval: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
    name: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    description: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    type_value: int | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    reconnection_method: int = field(
        default=1,
        metadata={
            "name": "reconnectionMethod",
            "type": "Attribute",
        },
    )
    refreshed_version: int = field(
        metadata={
            "name": "refreshedVersion",
            "type": "Attribute",
        }
    )
    min_refreshable_version: int = field(
        default=0,
        metadata={
            "name": "minRefreshableVersion",
            "type": "Attribute",
        },
    )
    save_password: bool = field(
        default=False,
        metadata={
            "name": "savePassword",
            "type": "Attribute",
        },
    )
    new: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    deleted: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    only_use_connection_file: bool = field(
        default=False,
        metadata={
            "name": "onlyUseConnectionFile",
            "type": "Attribute",
        },
    )
    background: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    refresh_on_load: bool = field(
        default=False,
        metadata={
            "name": "refreshOnLoad",
            "type": "Attribute",
        },
    )
    save_data: bool = field(
        default=False,
        metadata={
            "name": "saveData",
            "type": "Attribute",
        },
    )
    credentials: StCredMethod = field(
        default=StCredMethod.INTEGRATED,
        metadata={
            "type": "Attribute",
        },
    )
    single_sign_on_id: str | None = field(
        default=None,
        metadata={
            "name": "singleSignOnId",
            "type": "Attribute",
        },
    )

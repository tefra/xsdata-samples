from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_connection_1 import CtConnection1
from ooxml.models.ct_connector_locking import CtConnectorLocking
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtNonVisualConnectorProperties:
    class Meta:
        name = "CT_NonVisualConnectorProperties"

    cxn_sp_locks: CtConnectorLocking | None = field(
        default=None,
        metadata={
            "name": "cxnSpLocks",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    st_cxn: CtConnection1 | None = field(
        default=None,
        metadata={
            "name": "stCxn",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    end_cxn: CtConnection1 | None = field(
        default=None,
        metadata={
            "name": "endCxn",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )

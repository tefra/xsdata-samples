from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_data_refs import CtDataRefs
from ooxml.models.st_data_consolidate_function import StDataConsolidateFunction

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtDataConsolidate:
    class Meta:
        name = "CT_DataConsolidate"

    data_refs: CtDataRefs | None = field(
        default=None,
        metadata={
            "name": "dataRefs",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
        },
    )
    function: StDataConsolidateFunction = field(
        default=StDataConsolidateFunction.SUM,
        metadata={
            "type": "Attribute",
        },
    )
    start_labels: bool = field(
        default=False,
        metadata={
            "name": "startLabels",
            "type": "Attribute",
        },
    )
    left_labels: bool = field(
        default=False,
        metadata={
            "name": "leftLabels",
            "type": "Attribute",
        },
    )
    top_labels: bool = field(
        default=False,
        metadata={
            "name": "topLabels",
            "type": "Attribute",
        },
    )
    link: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )

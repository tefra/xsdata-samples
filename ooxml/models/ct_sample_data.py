from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_data_model import CtDataModel

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtSampleData:
    class Meta:
        name = "CT_SampleData"

    data_model: CtDataModel | None = field(
        default=None,
        metadata={
            "name": "dataModel",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    use_def: bool = field(
        default=False,
        metadata={
            "name": "useDef",
            "type": "Attribute",
        },
    )

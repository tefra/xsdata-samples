from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_data_model import CtDataModel

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class DataModel(CtDataModel):
    class Meta:
        name = "dataModel"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/diagram"

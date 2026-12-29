from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_parameter_1 import CtParameter1
from ooxml.models.st_algorithm_type import StAlgorithmType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtAlgorithm:
    class Meta:
        name = "CT_Algorithm"

    param: list[CtParameter1] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    ext_lst: CtOfficeArtExtensionList | None = field(
        default=None,
        metadata={
            "name": "extLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
    type_value: StAlgorithmType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    rev: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )

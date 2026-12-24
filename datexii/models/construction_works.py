from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.construction_work_type_enum_2 import (
    ConstructionWorkTypeEnum2,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.roadworks import Roadworks

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class ConstructionWorks(Roadworks):
    construction_work_type: ConstructionWorkTypeEnum2 = field(
        metadata={
            "name": "constructionWorkType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    construction_works_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_constructionWorksExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )

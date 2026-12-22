from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.construction_work_type_enum import ConstructionWorkTypeEnum
from siri.models.extension_type import ExtensionType
from siri.models.roadworks import Roadworks

__NAMESPACE__ = "http://datex2.eu/schema/2_0RC1/2_0"


@dataclass(kw_only=True)
class ConstructionWorks(Roadworks):
    construction_work_type: ConstructionWorkTypeEnum | None = field(
        default=None,
        metadata={
            "name": "constructionWorkType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )
    construction_works_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "constructionWorksExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/2_0RC1/2_0",
        },
    )

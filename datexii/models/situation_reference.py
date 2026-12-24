from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.global_reference import GlobalReference
from datexii.models.situation_versioned_reference_1 import (
    SituationVersionedReference1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class SituationReference(GlobalReference):
    object_reference: SituationVersionedReference1 = field(
        metadata={
            "name": "objectReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    situation_reference_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_situationReferenceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )

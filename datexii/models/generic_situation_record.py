from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.situation_record import SituationRecord

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class GenericSituationRecord(SituationRecord):
    generic_situation_record_name: str = field(
        metadata={
            "name": "genericSituationRecordName",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
            "max_length": 1024,
        }
    )
    generic_situation_record_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_genericSituationRecordExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )

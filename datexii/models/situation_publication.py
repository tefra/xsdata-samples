from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.payload_publication import PayloadPublication
from datexii.models.situation import Situation

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class SituationPublication(PayloadPublication):
    situation: list[Situation] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    situation_publication_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_situationPublicationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )

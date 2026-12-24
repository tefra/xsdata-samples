from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.situation_record import SituationRecord

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class ServiceInformation(SituationRecord):
    service_information_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_serviceInformationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )

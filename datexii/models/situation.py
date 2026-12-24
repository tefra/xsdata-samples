from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.extension_type import ExtensionType
from datexii.models.header_information import HeaderInformation
from datexii.models.international_identifier import InternationalIdentifier
from datexii.models.severity_enum_2 import SeverityEnum2
from datexii.models.situation_record import SituationRecord
from datexii.models.situation_reference import SituationReference

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class Situation:
    overall_severity: SeverityEnum2 | None = field(
        default=None,
        metadata={
            "name": "overallSeverity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    situation_version_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "situationVersionTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    header_information: HeaderInformation = field(
        metadata={
            "name": "headerInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    situation_record: list[SituationRecord] = field(
        default_factory=list,
        metadata={
            "name": "situationRecord",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
            "min_occurs": 1,
        },
    )
    related_situation: list[SituationReference] = field(
        default_factory=list,
        metadata={
            "name": "relatedSituation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    information_manager: InternationalIdentifier | None = field(
        default=None,
        metadata={
            "name": "informationManager",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    situation_summary: SituationRecord | None = field(
        default=None,
        metadata={
            "name": "situationSummary",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    situation_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_situationExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )

from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.cause import Cause
from datexii.models.comment import Comment
from datexii.models.confidentiality_value_enum_2 import (
    ConfidentialityValueEnum2,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.impact import Impact
from datexii.models.international_identifier import InternationalIdentifier
from datexii.models.location_reference import LocationReference
from datexii.models.probability_of_occurrence_enum_2 import (
    ProbabilityOfOccurrenceEnum2,
)
from datexii.models.severity_enum_2 import SeverityEnum2
from datexii.models.source import Source
from datexii.models.url_link import UrlLink
from datexii.models.validity import Validity

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class SituationRecord:
    situation_record_creation_reference: str | None = field(
        default=None,
        metadata={
            "name": "situationRecordCreationReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
            "max_length": 1024,
        },
    )
    situation_record_creation_time: XmlDateTime = field(
        metadata={
            "name": "situationRecordCreationTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    situation_record_observation_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "situationRecordObservationTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    situation_record_version_time: XmlDateTime = field(
        metadata={
            "name": "situationRecordVersionTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    situation_record_first_supplier_version_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "situationRecordFirstSupplierVersionTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    confidentiality_override: ConfidentialityValueEnum2 | None = field(
        default=None,
        metadata={
            "name": "confidentialityOverride",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    probability_of_occurrence: ProbabilityOfOccurrenceEnum2 = field(
        metadata={
            "name": "probabilityOfOccurrence",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    severity: SeverityEnum2 | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    safety_related_message: bool | None = field(
        default=None,
        metadata={
            "name": "safetyRelatedMessage",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    source: Source | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    validity: Validity = field(
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    impact: Impact | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    cause: Cause | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    general_public_comment: list[Comment] = field(
        default_factory=list,
        metadata={
            "name": "generalPublicComment",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    non_general_public_comment: list[Comment] = field(
        default_factory=list,
        metadata={
            "name": "nonGeneralPublicComment",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    url_link: list[UrlLink] = field(
        default_factory=list,
        metadata={
            "name": "urlLink",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    location_reference: LocationReference = field(
        metadata={
            "name": "locationReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    information_manager_override: InternationalIdentifier | None = field(
        default=None,
        metadata={
            "name": "informationManagerOverride",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    impact_on_opposite_direction: Impact | None = field(
        default=None,
        metadata={
            "name": "impactOnOppositeDirection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    situation_record_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_situationRecordExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )

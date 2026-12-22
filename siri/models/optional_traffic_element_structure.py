from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.cause import Cause
from siri.models.comment import Comment
from siri.models.extension_type import ExtensionType
from siri.models.group_of_locations import GroupOfLocations
from siri.models.impact import Impact
from siri.models.management import Management
from siri.models.probability_of_occurrence_enum import (
    ProbabilityOfOccurrenceEnum,
)
from siri.models.source import Source
from siri.models.validity import Validity

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class OptionalTrafficElementStructure:
    """
    An event which is not planned by the traffic OPERATOR, which is
    affecting, or has the potential to affect traffic flow.

    This SIRI-SX element embeds the Datex 2 TrafficElement, making all
    elements optional because they may alternatvielky be specified by
    common SIRI-SRX SITUATION elements.

    :ivar situation_record_creation_reference: A unique alphanumeric
        reference (either an external reference or GUID) of the
        SITUATIONRecord object (the first version of the record) that
        was created by the original supplier.
    :ivar situation_record_creation_time: The date/time that the
        SITUATION Record object (the first version of the record) was
        created by the original supplier.
    :ivar situation_record_observation_time: The date/time that the
        information represented by the current version of the
        SITUATIONRecord was observed by the original (potentially
        external) source of the information.
    :ivar situation_record_version: Each record within a SITUATION may
        iterate through a series of versions during its life time. The
        SITUATION record version uniquely identifies the version of a
        particular record within a SITUATION. It is generated and used
        by systems external to DATEX 2.
    :ivar situation_record_version_time: The date/time that this current
        version of the SITUATION Record was written into the database of
        the supplier which is involved in the data exchange.
    :ivar situation_record_first_supplier_version_time: The date/time
        that the current version of the SITUATION Record was written
        into the database of the original supplier in the supply chain.
    :ivar probability_of_occurrence: An assessment of the degree of
        likelihood that the reported event will occur.
    :ivar source:
    :ivar validity:
    :ivar impact: Impact of Road SITUATION as specified by Datex2.
    :ivar cause: Impact of Road SITUATION as specified by Datex2 model.
    :ivar general_public_comment: Datex 2 comments for public use.
    :ivar non_general_public_comment: Ccomments not for public use.
    :ivar group_of_locations: Datex 2 model of where event is taking
        place on the road.
    :ivar management:
    :ivar situation_record_extension:
    :ivar traffic_element_extension:
    """

    situation_record_creation_reference: str = field(
        metadata={
            "name": "situationRecordCreationReference",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "max_length": 1024,
        }
    )
    situation_record_creation_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "situationRecordCreationTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_record_observation_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "situationRecordObservationTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_record_version: int | None = field(
        default=None,
        metadata={
            "name": "situationRecordVersion",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_record_version_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "situationRecordVersionTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_record_first_supplier_version_time: XmlDateTime = field(
        metadata={
            "name": "situationRecordFirstSupplierVersionTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    probability_of_occurrence: ProbabilityOfOccurrenceEnum | None = field(
        default=None,
        metadata={
            "name": "probabilityOfOccurrence",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    source: Source | None = field(
        default=None,
        metadata={
            "name": "Source",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    validity: Validity | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    impact: Impact | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    cause: Cause | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    general_public_comment: list[Comment] = field(
        default_factory=list,
        metadata={
            "name": "generalPublicComment",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    non_general_public_comment: list[Comment] = field(
        default_factory=list,
        metadata={
            "name": "nonGeneralPublicComment",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    group_of_locations: GroupOfLocations | None = field(
        default=None,
        metadata={
            "name": "groupOfLocations",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    management: Management | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_record_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "situationRecordExtension",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    traffic_element_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "trafficElementExtension",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )

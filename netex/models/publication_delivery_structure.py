from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime, XmlDuration

from .data_objects_rel_structure import DataObjectsRelStructure
from .multilingual_string import MultilingualString
from .participant_ref import ParticipantRef
from .publication_request_structure import PublicationRequestStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PublicationDeliveryStructure:
    """
    Type for Publication Delivery.

    Attributes:
        publication_timestamp: Time of output of data.
        participant_ref:
        publication_request: Echo Request used to create bulk response.
        publication_refresh_interval: How often data in publication is
            refreshed.
        description: Description of contents.
        data_objects: NeTEx Entities of any type.
        version:
    """

    publication_timestamp: XmlDateTime = field(
        metadata={
            "name": "PublicationTimestamp",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    participant_ref: ParticipantRef = field(
        metadata={
            "name": "ParticipantRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        }
    )
    publication_request: PublicationRequestStructure | None = field(
        default=None,
        metadata={
            "name": "PublicationRequest",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    publication_refresh_interval: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "PublicationRefreshInterval",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    data_objects: DataObjectsRelStructure | None = field(
        default=None,
        metadata={
            "name": "dataObjects",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    version: str = field(
        default="1.0",
        metadata={
            "type": "Attribute",
        },
    )

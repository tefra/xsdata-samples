from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime, XmlDuration

from .output_detail_enumeration import OutputDetailEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class NetworkFrameRequestPolicyStructure:
    """
    Parameters that affect the request processing.

    Mostly act to reduce the number of stops returned.

    Attributes:
        maximum_number_of_elements: Maximum number of objects to include
            in response. If absent, include all instances.
        include_deleted: Whether to include in response. elements
            flagged as deleted. By default this will be false.
        urgency: Allows requestor to indicate a relative urgency of
            request. A longer period can be specified for non urgent
            requests, e.g. to get historic data. If not specified assume
            best possible response desired, preferably immediate.
        must_have_by: Allows requestor to indicate that if data cannot
            be supplied by a given time it will not be useful. Can be
            used to prioritize data on systems working at full load.
        language: Preferred language for text elements in response.
        request_detail: Level of detail to return. Default is all. All =
            Return all data and geometry, but not Xref NoGeometry =
            Return all, omitting geometry. XRef - Return Cross Reference
            data , e.g. links for zones.
    """

    maximum_number_of_elements: int | None = field(
        default=None,
        metadata={
            "name": "MaximumNumberOfElements",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    include_deleted: bool | None = field(
        default=None,
        metadata={
            "name": "IncludeDeleted",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "false",
        },
    )
    urgency: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "Urgency",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    must_have_by: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "MustHaveBy",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    language: str | None = field(
        default=None,
        metadata={
            "name": "Language",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    request_detail: Sequence[OutputDetailEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "RequestDetail",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
        },
    )

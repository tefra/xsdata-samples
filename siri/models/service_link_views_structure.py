from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.service_link_view_structure import ServiceLinkViewStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ServiceLinkViewsStructure:
    """
    Provides information about updated SERVICE LINKs.
    """

    service_link_view: list[ServiceLinkViewStructure] = field(
        default_factory=list,
        metadata={
            "name": "ServiceLinkView",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )

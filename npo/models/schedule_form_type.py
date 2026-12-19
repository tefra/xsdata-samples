from __future__ import annotations

from dataclasses import dataclass, field

from npo.models.media_search_type import MediaSearchType

__NAMESPACE__ = "urn:vpro:api:2013"


@dataclass(kw_only=True)
class ScheduleFormType:
    class Meta:
        name = "scheduleFormType"

    searches: MediaSearchType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:api:2013",
        },
    )
    highlight: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )

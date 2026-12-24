from __future__ import annotations

from dataclasses import dataclass

from npo.models.media_result_type import MediaResultType

__NAMESPACE__ = "urn:vpro:api:2013"


@dataclass(kw_only=True)
class MediaResult(MediaResultType):
    class Meta:
        name = "mediaResult"
        namespace = "urn:vpro:api:2013"

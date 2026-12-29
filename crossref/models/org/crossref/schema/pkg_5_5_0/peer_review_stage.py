from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


class PeerReviewStage(StrEnum):
    PRE_PUBLICATION = "pre-publication"
    POST_PUBLICATION = "post-publication"

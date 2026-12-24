from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:vpro:media:2009"


class TwitterTypeType(StrEnum):
    ACCOUNT = "ACCOUNT"
    HASHTAG = "HASHTAG"
    BSKY = "BSKY"
    LINKEDIN = "LINKEDIN"
    FACEBOOK = "FACEBOOK"
    INSTAGRAM = "INSTAGRAM"
    MASTODON = "MASTODON"
    OTHER = "OTHER"

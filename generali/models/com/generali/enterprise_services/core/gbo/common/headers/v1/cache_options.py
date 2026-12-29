from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/headers/v1"
)


class CacheOptions(StrEnum):
    """
    :cvar YES: Use cache during queries by default (code may override
        this).
    :cvar NO: Cache must be ignored, retrieve data from the back-end
        instead
    :cvar DEFAULT: The service can decide whether or not to use a cache
    """

    YES = "yes"
    NO = "no"
    DEFAULT = "default"

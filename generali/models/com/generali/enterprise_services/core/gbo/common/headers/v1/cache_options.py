from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/headers/v1"
)


class CacheOptions(StrEnum):
    YES = "yes"
    NO = "no"
    DEFAULT = "default"


CacheOptions.YES.__doc__ = (
    "Use cache during queries by default (code may override this)."
)
CacheOptions.NO.__doc__ = (
    "Cache must be ignored, retrieve data from the back-end instead"
)
CacheOptions.DEFAULT.__doc__ = (
    "The service can decide whether or not to use a cache"
)

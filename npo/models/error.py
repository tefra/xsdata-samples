from __future__ import annotations

from dataclasses import dataclass

from npo.models.error_type import ErrorType

__NAMESPACE__ = "urn:vpro:api:2013"


@dataclass(kw_only=True)
class Error(ErrorType):
    class Meta:
        name = "error"
        namespace = "urn:vpro:api:2013"

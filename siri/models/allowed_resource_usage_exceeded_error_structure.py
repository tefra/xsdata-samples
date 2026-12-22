from __future__ import annotations

from dataclasses import dataclass

from siri.models.error_code_structure import ErrorCodeStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AllowedResourceUsageExceededErrorStructure(ErrorCodeStructure):
    """
    Type for error: Allowed Resource Usage Exceeded.
    """

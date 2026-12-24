from __future__ import annotations

from dataclasses import dataclass

from npo.models.suggest_result_type import SuggestResultType

__NAMESPACE__ = "urn:vpro:api:2013"


@dataclass(kw_only=True)
class SuggestResult(SuggestResultType):
    class Meta:
        name = "suggestResult"
        namespace = "urn:vpro:api:2013"

from __future__ import annotations

from dataclasses import dataclass

from npo.models.change_type import ChangeType

__NAMESPACE__ = "urn:vpro:api:2013"


@dataclass(kw_only=True)
class Change(ChangeType):
    class Meta:
        name = "change"
        namespace = "urn:vpro:api:2013"

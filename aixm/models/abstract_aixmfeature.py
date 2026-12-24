from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_aixmfeature_type import AbstractAixmfeatureType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractAixmfeature(AbstractAixmfeatureType):
    """
    Substitution head for AIXM features.
    """

    class Meta:
        name = "AbstractAIXMFeature"
        namespace = "http://www.aixm.aero/schema/5.1.1"

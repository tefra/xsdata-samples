from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class VolumeTitle:
    """
    Book volume title in a citation.
    """

    class Meta:
        name = "volume_title"
        namespace = "http://www.crossref.org/schema/5.5.0"

    value: str = field()

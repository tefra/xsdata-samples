from __future__ import annotations

from dataclasses import dataclass

from aixm.models.arc_type_2 import ArcType2

__NAMESPACE__ = "http://www.w3.org/1999/xlink"


@dataclass(kw_only=True)
class ArcAbstract(ArcType2):
    class Meta:
        name = "arc"
        namespace = "http://www.w3.org/1999/xlink"

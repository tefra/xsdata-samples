from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_image import CtImage

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class Image(CtImage):
    class Meta:
        name = "image"
        namespace = "urn:schemas-microsoft-com:vml"

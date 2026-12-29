from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_image_data import CtImageData

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


@dataclass(kw_only=True)
class Imagedata(CtImageData):
    class Meta:
        name = "imagedata"
        namespace = "urn:schemas-microsoft-com:vml"

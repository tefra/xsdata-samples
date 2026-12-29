from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_video_file import CtVideoFile

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class VideoFile(CtVideoFile):
    class Meta:
        name = "videoFile"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/main"

from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.siri.org.uk/siri"


class ContentTypeEnumeration(StrEnum):
    """
    Allowed values for contentType attribute (+v2.3).

    :cvar TEXT_PLAIN: Plain text
    :cvar TEXT_HTML: HTML text
    :cvar TEXT_MARKDOWN: Markdown text
    :cvar AUDIO_AAC: AAC audio file
    :cvar AUDIO_MPEG: MPEG audio file (e.g., mp3)
    :cvar AUDIO_MP4: MP4 audio file
    :cvar AUDIO_OGG: OGG audio file
    :cvar IMAGE_GIF: GIF image file
    :cvar IMAGE_JPEG: JPEG image file
    :cvar IMAGE_PNG: PNG image file
    :cvar VIDEO_MP4: MP4 video file
    :cvar VIDEO_MPEG: MPEG video file
    :cvar VIDEO_OGG: OGG video file
    """

    TEXT_PLAIN = "text/plain"
    TEXT_HTML = "text/html"
    TEXT_MARKDOWN = "text/markdown"
    AUDIO_AAC = "audio/aac"
    AUDIO_MPEG = "audio/mpeg"
    AUDIO_MP4 = "audio/mp4"
    AUDIO_OGG = "audio/ogg"
    IMAGE_GIF = "image/gif"
    IMAGE_JPEG = "image/jpeg"
    IMAGE_PNG = "image/png"
    VIDEO_MP4 = "video/mp4"
    VIDEO_MPEG = "video/mpeg"
    VIDEO_OGG = "video/ogg"

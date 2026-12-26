from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.appearance import Appearance
from musicxml.models.concert_score import ConcertScore
from musicxml.models.lyric_font import LyricFont
from musicxml.models.lyric_language import LyricLanguage
from musicxml.models.music_font import MusicFont
from musicxml.models.page_layout import PageLayout
from musicxml.models.scaling import Scaling
from musicxml.models.staff_layout import StaffLayout
from musicxml.models.system_layout import SystemLayout
from musicxml.models.word_font import WordFont


@dataclass(kw_only=True)
class Defaults:
    class Meta:
        name = "defaults"

    scaling: Scaling | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    concert_score: ConcertScore | None = field(
        default=None,
        metadata={
            "name": "concert-score",
            "type": "Element",
        },
    )
    page_layout: PageLayout | None = field(
        default=None,
        metadata={
            "name": "page-layout",
            "type": "Element",
        },
    )
    system_layout: SystemLayout | None = field(
        default=None,
        metadata={
            "name": "system-layout",
            "type": "Element",
        },
    )
    staff_layout: list[StaffLayout] = field(
        default_factory=list,
        metadata={
            "name": "staff-layout",
            "type": "Element",
        },
    )
    appearance: Appearance | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    music_font: MusicFont | None = field(
        default=None,
        metadata={
            "name": "music-font",
            "type": "Element",
        },
    )
    word_font: WordFont | None = field(
        default=None,
        metadata={
            "name": "word-font",
            "type": "Element",
        },
    )
    lyric_font: list[LyricFont] = field(
        default_factory=list,
        metadata={
            "name": "lyric-font",
            "type": "Element",
        },
    )
    lyric_language: list[LyricLanguage] = field(
        default_factory=list,
        metadata={
            "name": "lyric-language",
            "type": "Element",
        },
    )

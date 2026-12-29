from ooxml.models.ct_border_1 import CtBorder1
from ooxml.models.ct_color_2 import CtColor2
from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_doc_defaults import CtDocDefaults
from ooxml.models.ct_fonts_1 import CtFonts1
from ooxml.models.ct_jc import CtJc
from ooxml.models.ct_language import CtLanguage
from ooxml.models.ct_latent_styles import CtLatentStyles
from ooxml.models.ct_long_hex_number import CtLongHexNumber
from ooxml.models.ct_lsd_exception import CtLsdException
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_pbdr import CtPbdr
from ooxml.models.ct_ppr_default import CtPprDefault
from ooxml.models.ct_ppr_general import CtPprGeneral
from ooxml.models.ct_rpr_2 import CtRpr2
from ooxml.models.ct_rpr_default import CtRprDefault
from ooxml.models.ct_string_2 import CtString2
from ooxml.models.ct_style_3 import CtStyle3
from ooxml.models.ct_tab_stop import CtTabStop
from ooxml.models.ct_tabs import CtTabs
from ooxml.models.ct_tbl_cell_mar import CtTblCellMar
from ooxml.models.ct_tbl_pr_base import CtTblPrBase
from ooxml.models.ct_tbl_width import CtTblWidth
from ooxml.models.st_border import StBorder
from ooxml.models.st_jc_2 import StJc2
from ooxml.models.st_style_type import StStyleType
from ooxml.models.st_tab_jc import StTabJc
from ooxml.models.st_tbl_width import StTblWidth
from ooxml.models.st_theme import StTheme
from ooxml.models.styles import Styles


obj = Styles(
    doc_defaults=CtDocDefaults(
        r_pr_default=CtRprDefault(
            r_pr=CtRpr2(
                choice=[
                    CtFonts1(
                        ascii_theme=StTheme.MINOR_HANSI,
                        h_ansi_theme=StTheme.MINOR_HANSI,
                        east_asia_theme=StTheme.MINOR_EAST_ASIA,
                        cstheme=StTheme.MINOR_BIDI
                    ),
                    CtRpr2.Kern(
                        val=2
                    ),
                    CtRpr2.Sz(
                        val=21
                    ),
                    CtRpr2.SzCs(
                        val=22
                    ),
                    CtLanguage(
                        val='en-US',
                        east_asia='zh-CN',
                        bidi='ar-SA'
                    ),
                ]
            )
        ),
        p_pr_default=CtPprDefault(

        )
    ),
    latent_styles=CtLatentStyles(
        lsd_exception=[
            CtLsdException(
                name='Normal',
                ui_priority=0,
                semi_hidden=False,
                unhide_when_used=False,
                q_format=True
            ),
            CtLsdException(
                name='heading 1',
                ui_priority=9,
                semi_hidden=False,
                unhide_when_used=False,
                q_format=True
            ),
            CtLsdException(
                name='heading 2',
                ui_priority=9,
                q_format=True
            ),
            CtLsdException(
                name='heading 3',
                ui_priority=9,
                q_format=True
            ),
            CtLsdException(
                name='heading 4',
                ui_priority=9,
                q_format=True
            ),
            CtLsdException(
                name='heading 5',
                ui_priority=9,
                q_format=True
            ),
            CtLsdException(
                name='heading 6',
                ui_priority=9,
                q_format=True
            ),
            CtLsdException(
                name='heading 7',
                ui_priority=9,
                q_format=True
            ),
            CtLsdException(
                name='heading 8',
                ui_priority=9,
                q_format=True
            ),
            CtLsdException(
                name='heading 9',
                ui_priority=9,
                q_format=True
            ),
            CtLsdException(
                name='toc 1',
                ui_priority=39
            ),
            CtLsdException(
                name='toc 2',
                ui_priority=39
            ),
            CtLsdException(
                name='toc 3',
                ui_priority=39
            ),
            CtLsdException(
                name='toc 4',
                ui_priority=39
            ),
            CtLsdException(
                name='toc 5',
                ui_priority=39
            ),
            CtLsdException(
                name='toc 6',
                ui_priority=39
            ),
            CtLsdException(
                name='toc 7',
                ui_priority=39
            ),
            CtLsdException(
                name='toc 8',
                ui_priority=39
            ),
            CtLsdException(
                name='toc 9',
                ui_priority=39
            ),
            CtLsdException(
                name='caption',
                ui_priority=35,
                q_format=True
            ),
            CtLsdException(
                name='Title',
                ui_priority=10,
                semi_hidden=False,
                unhide_when_used=False,
                q_format=True
            ),
            CtLsdException(
                name='Default Paragraph Font',
                ui_priority=1
            ),
            CtLsdException(
                name='Subtitle',
                ui_priority=11,
                semi_hidden=False,
                unhide_when_used=False,
                q_format=True
            ),
            CtLsdException(
                name='Strong',
                ui_priority=22,
                semi_hidden=False,
                unhide_when_used=False,
                q_format=True
            ),
            CtLsdException(
                name='Emphasis',
                ui_priority=20,
                semi_hidden=False,
                unhide_when_used=False,
                q_format=True
            ),
            CtLsdException(
                name='Table Grid',
                ui_priority=59,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Placeholder Text',
                unhide_when_used=False
            ),
            CtLsdException(
                name='No Spacing',
                ui_priority=1,
                semi_hidden=False,
                unhide_when_used=False,
                q_format=True
            ),
            CtLsdException(
                name='Light Shading',
                ui_priority=60,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Light List',
                ui_priority=61,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Light Grid',
                ui_priority=62,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Shading 1',
                ui_priority=63,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Shading 2',
                ui_priority=64,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium List 1',
                ui_priority=65,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium List 2',
                ui_priority=66,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Grid 1',
                ui_priority=67,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Grid 2',
                ui_priority=68,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Grid 3',
                ui_priority=69,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Dark List',
                ui_priority=70,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Colorful Shading',
                ui_priority=71,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Colorful List',
                ui_priority=72,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Colorful Grid',
                ui_priority=73,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Light Shading Accent 1',
                ui_priority=60,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Light List Accent 1',
                ui_priority=61,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Light Grid Accent 1',
                ui_priority=62,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Shading 1 Accent 1',
                ui_priority=63,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Shading 2 Accent 1',
                ui_priority=64,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium List 1 Accent 1',
                ui_priority=65,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Revision',
                unhide_when_used=False
            ),
            CtLsdException(
                name='List Paragraph',
                ui_priority=34,
                semi_hidden=False,
                unhide_when_used=False,
                q_format=True
            ),
            CtLsdException(
                name='Quote',
                ui_priority=29,
                semi_hidden=False,
                unhide_when_used=False,
                q_format=True
            ),
            CtLsdException(
                name='Intense Quote',
                ui_priority=30,
                semi_hidden=False,
                unhide_when_used=False,
                q_format=True
            ),
            CtLsdException(
                name='Medium List 2 Accent 1',
                ui_priority=66,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Grid 1 Accent 1',
                ui_priority=67,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Grid 2 Accent 1',
                ui_priority=68,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Grid 3 Accent 1',
                ui_priority=69,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Dark List Accent 1',
                ui_priority=70,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Colorful Shading Accent 1',
                ui_priority=71,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Colorful List Accent 1',
                ui_priority=72,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Colorful Grid Accent 1',
                ui_priority=73,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Light Shading Accent 2',
                ui_priority=60,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Light List Accent 2',
                ui_priority=61,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Light Grid Accent 2',
                ui_priority=62,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Shading 1 Accent 2',
                ui_priority=63,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Shading 2 Accent 2',
                ui_priority=64,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium List 1 Accent 2',
                ui_priority=65,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium List 2 Accent 2',
                ui_priority=66,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Grid 1 Accent 2',
                ui_priority=67,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Grid 2 Accent 2',
                ui_priority=68,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Grid 3 Accent 2',
                ui_priority=69,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Dark List Accent 2',
                ui_priority=70,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Colorful Shading Accent 2',
                ui_priority=71,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Colorful List Accent 2',
                ui_priority=72,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Colorful Grid Accent 2',
                ui_priority=73,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Light Shading Accent 3',
                ui_priority=60,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Light List Accent 3',
                ui_priority=61,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Light Grid Accent 3',
                ui_priority=62,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Shading 1 Accent 3',
                ui_priority=63,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Shading 2 Accent 3',
                ui_priority=64,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium List 1 Accent 3',
                ui_priority=65,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium List 2 Accent 3',
                ui_priority=66,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Grid 1 Accent 3',
                ui_priority=67,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Grid 2 Accent 3',
                ui_priority=68,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Grid 3 Accent 3',
                ui_priority=69,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Dark List Accent 3',
                ui_priority=70,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Colorful Shading Accent 3',
                ui_priority=71,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Colorful List Accent 3',
                ui_priority=72,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Colorful Grid Accent 3',
                ui_priority=73,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Light Shading Accent 4',
                ui_priority=60,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Light List Accent 4',
                ui_priority=61,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Light Grid Accent 4',
                ui_priority=62,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Shading 1 Accent 4',
                ui_priority=63,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Shading 2 Accent 4',
                ui_priority=64,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium List 1 Accent 4',
                ui_priority=65,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium List 2 Accent 4',
                ui_priority=66,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Grid 1 Accent 4',
                ui_priority=67,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Grid 2 Accent 4',
                ui_priority=68,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Grid 3 Accent 4',
                ui_priority=69,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Dark List Accent 4',
                ui_priority=70,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Colorful Shading Accent 4',
                ui_priority=71,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Colorful List Accent 4',
                ui_priority=72,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Colorful Grid Accent 4',
                ui_priority=73,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Light Shading Accent 5',
                ui_priority=60,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Light List Accent 5',
                ui_priority=61,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Light Grid Accent 5',
                ui_priority=62,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Shading 1 Accent 5',
                ui_priority=63,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Shading 2 Accent 5',
                ui_priority=64,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium List 1 Accent 5',
                ui_priority=65,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium List 2 Accent 5',
                ui_priority=66,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Grid 1 Accent 5',
                ui_priority=67,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Grid 2 Accent 5',
                ui_priority=68,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Grid 3 Accent 5',
                ui_priority=69,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Dark List Accent 5',
                ui_priority=70,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Colorful Shading Accent 5',
                ui_priority=71,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Colorful List Accent 5',
                ui_priority=72,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Colorful Grid Accent 5',
                ui_priority=73,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Light Shading Accent 6',
                ui_priority=60,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Light List Accent 6',
                ui_priority=61,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Light Grid Accent 6',
                ui_priority=62,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Shading 1 Accent 6',
                ui_priority=63,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Shading 2 Accent 6',
                ui_priority=64,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium List 1 Accent 6',
                ui_priority=65,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium List 2 Accent 6',
                ui_priority=66,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Grid 1 Accent 6',
                ui_priority=67,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Grid 2 Accent 6',
                ui_priority=68,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Medium Grid 3 Accent 6',
                ui_priority=69,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Dark List Accent 6',
                ui_priority=70,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Colorful Shading Accent 6',
                ui_priority=71,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Colorful List Accent 6',
                ui_priority=72,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Colorful Grid Accent 6',
                ui_priority=73,
                semi_hidden=False,
                unhide_when_used=False
            ),
            CtLsdException(
                name='Subtle Emphasis',
                ui_priority=19,
                semi_hidden=False,
                unhide_when_used=False,
                q_format=True
            ),
            CtLsdException(
                name='Intense Emphasis',
                ui_priority=21,
                semi_hidden=False,
                unhide_when_used=False,
                q_format=True
            ),
            CtLsdException(
                name='Subtle Reference',
                ui_priority=31,
                semi_hidden=False,
                unhide_when_used=False,
                q_format=True
            ),
            CtLsdException(
                name='Intense Reference',
                ui_priority=32,
                semi_hidden=False,
                unhide_when_used=False,
                q_format=True
            ),
            CtLsdException(
                name='Book Title',
                ui_priority=33,
                semi_hidden=False,
                unhide_when_used=False,
                q_format=True
            ),
            CtLsdException(
                name='Bibliography',
                ui_priority=37
            ),
            CtLsdException(
                name='TOC Heading',
                ui_priority=39,
                q_format=True
            ),
        ],
        def_locked_state=False,
        def_uipriority=99,
        def_semi_hidden=True,
        def_unhide_when_used=True,
        def_qformat=False,
        count=267
    ),
    style=[
        CtStyle3(
            name=CtString2(
                val='Normal'
            ),
            q_format=CtOnOff2(

            ),
            rsid=CtLongHexNumber(
                val=b'\x00\xcb=\x0c'
            ),
            p_pr=CtPprGeneral(
                widow_control=CtOnOff2(
                    val=False
                ),
                jc=CtJc(
                    val=StJc2.BOTH
                )
            ),
            type_value=StStyleType.PARAGRAPH,
            style_id='Normal',
            default=True
        ),
        CtStyle3(
            name=CtString2(
                val='Default Paragraph Font'
            ),
            ui_priority=CtDecimalNumber(
                val=1
            ),
            semi_hidden=CtOnOff2(

            ),
            unhide_when_used=CtOnOff2(

            ),
            type_value=StStyleType.CHARACTER,
            style_id='DefaultParagraphFont',
            default=True
        ),
        CtStyle3(
            name=CtString2(
                val='Normal Table'
            ),
            ui_priority=CtDecimalNumber(
                val=99
            ),
            semi_hidden=CtOnOff2(

            ),
            unhide_when_used=CtOnOff2(

            ),
            q_format=CtOnOff2(

            ),
            tbl_pr=CtTblPrBase(
                tbl_ind=CtTblWidth(
                    w=0,
                    type_value=StTblWidth.DXA
                ),
                tbl_cell_mar=CtTblCellMar(
                    top=CtTblWidth(
                        w=0,
                        type_value=StTblWidth.DXA
                    ),
                    left=CtTblWidth(
                        w=108,
                        type_value=StTblWidth.DXA
                    ),
                    bottom=CtTblWidth(
                        w=0,
                        type_value=StTblWidth.DXA
                    ),
                    right=CtTblWidth(
                        w=108,
                        type_value=StTblWidth.DXA
                    )
                )
            ),
            type_value=StStyleType.TABLE,
            style_id='TableNormal',
            default=True
        ),
        CtStyle3(
            name=CtString2(
                val='No List'
            ),
            ui_priority=CtDecimalNumber(
                val=99
            ),
            semi_hidden=CtOnOff2(

            ),
            unhide_when_used=CtOnOff2(

            ),
            type_value=StStyleType.NUMBERING,
            style_id='NoList',
            default=True
        ),
        CtStyle3(
            name=CtString2(
                val='header'
            ),
            based_on=CtString2(
                val='Normal'
            ),
            link=CtString2(
                val='HeaderChar'
            ),
            ui_priority=CtDecimalNumber(
                val=99
            ),
            semi_hidden=CtOnOff2(

            ),
            unhide_when_used=CtOnOff2(

            ),
            rsid=CtLongHexNumber(
                val=b'\x00-\x12\x0b'
            ),
            p_pr=CtPprGeneral(
                p_bdr=CtPbdr(
                    bottom=CtBorder1(
                        val=StBorder.SINGLE,
                        sz=6,
                        space=1
                    )
                ),
                tabs=CtTabs(
                    tab=[
                        CtTabStop(
                            val=StTabJc.CENTER,
                            pos=4153
                        ),
                        CtTabStop(
                            val=StTabJc.RIGHT,
                            pos=8306
                        ),
                    ]
                ),
                snap_to_grid=CtOnOff2(
                    val=False
                ),
                jc=CtJc(
                    val=StJc2.CENTER
                )
            ),
            r_pr=CtRpr2(
                choice=[
                    CtRpr2.Sz(
                        val=18
                    ),
                    CtRpr2.SzCs(
                        val=18
                    ),
                ]
            ),
            type_value=StStyleType.PARAGRAPH,
            style_id='Header'
        ),
        CtStyle3(
            name=CtString2(
                val='Header Char'
            ),
            based_on=CtString2(
                val='DefaultParagraphFont'
            ),
            link=CtString2(
                val='Header'
            ),
            ui_priority=CtDecimalNumber(
                val=99
            ),
            semi_hidden=CtOnOff2(

            ),
            rsid=CtLongHexNumber(
                val=b'\x00-\x12\x0b'
            ),
            r_pr=CtRpr2(
                choice=[
                    CtRpr2.Sz(
                        val=18
                    ),
                    CtRpr2.SzCs(
                        val=18
                    ),
                ]
            ),
            type_value=StStyleType.CHARACTER,
            style_id='HeaderChar',
            custom_style=True
        ),
        CtStyle3(
            name=CtString2(
                val='footer'
            ),
            based_on=CtString2(
                val='Normal'
            ),
            link=CtString2(
                val='FooterChar'
            ),
            ui_priority=CtDecimalNumber(
                val=99
            ),
            semi_hidden=CtOnOff2(

            ),
            unhide_when_used=CtOnOff2(

            ),
            rsid=CtLongHexNumber(
                val=b'\x00-\x12\x0b'
            ),
            p_pr=CtPprGeneral(
                tabs=CtTabs(
                    tab=[
                        CtTabStop(
                            val=StTabJc.CENTER,
                            pos=4153
                        ),
                        CtTabStop(
                            val=StTabJc.RIGHT,
                            pos=8306
                        ),
                    ]
                ),
                snap_to_grid=CtOnOff2(
                    val=False
                ),
                jc=CtJc(
                    val=StJc2.LEFT
                )
            ),
            r_pr=CtRpr2(
                choice=[
                    CtRpr2.Sz(
                        val=18
                    ),
                    CtRpr2.SzCs(
                        val=18
                    ),
                ]
            ),
            type_value=StStyleType.PARAGRAPH,
            style_id='Footer'
        ),
        CtStyle3(
            name=CtString2(
                val='Footer Char'
            ),
            based_on=CtString2(
                val='DefaultParagraphFont'
            ),
            link=CtString2(
                val='Footer'
            ),
            ui_priority=CtDecimalNumber(
                val=99
            ),
            semi_hidden=CtOnOff2(

            ),
            rsid=CtLongHexNumber(
                val=b'\x00-\x12\x0b'
            ),
            r_pr=CtRpr2(
                choice=[
                    CtRpr2.Sz(
                        val=18
                    ),
                    CtRpr2.SzCs(
                        val=18
                    ),
                ]
            ),
            type_value=StStyleType.CHARACTER,
            style_id='FooterChar',
            custom_style=True
        ),
        CtStyle3(
            name=CtString2(
                val='Placeholder Text'
            ),
            based_on=CtString2(
                val='DefaultParagraphFont'
            ),
            ui_priority=CtDecimalNumber(
                val=99
            ),
            semi_hidden=CtOnOff2(

            ),
            rsid=CtLongHexNumber(
                val=b'\x00-\x12\x0b'
            ),
            r_pr=CtRpr2(
                choice=[
                    CtColor2(
                        val=b'\x80\x80\x80'
                    ),
                ]
            ),
            type_value=StStyleType.CHARACTER,
            style_id='PlaceholderText'
        ),
        CtStyle3(
            name=CtString2(
                val='Balloon Text'
            ),
            based_on=CtString2(
                val='Normal'
            ),
            link=CtString2(
                val='BalloonTextChar'
            ),
            ui_priority=CtDecimalNumber(
                val=99
            ),
            semi_hidden=CtOnOff2(

            ),
            unhide_when_used=CtOnOff2(

            ),
            rsid=CtLongHexNumber(
                val=b'\x00-\x12\x0b'
            ),
            r_pr=CtRpr2(
                choice=[
                    CtRpr2.Sz(
                        val=16
                    ),
                    CtRpr2.SzCs(
                        val=16
                    ),
                ]
            ),
            type_value=StStyleType.PARAGRAPH,
            style_id='BalloonText'
        ),
        CtStyle3(
            name=CtString2(
                val='Balloon Text Char'
            ),
            based_on=CtString2(
                val='DefaultParagraphFont'
            ),
            link=CtString2(
                val='BalloonText'
            ),
            ui_priority=CtDecimalNumber(
                val=99
            ),
            semi_hidden=CtOnOff2(

            ),
            rsid=CtLongHexNumber(
                val=b'\x00-\x12\x0b'
            ),
            r_pr=CtRpr2(
                choice=[
                    CtRpr2.Sz(
                        val=16
                    ),
                    CtRpr2.SzCs(
                        val=16
                    ),
                ]
            ),
            type_value=StStyleType.CHARACTER,
            style_id='BalloonTextChar',
            custom_style=True
        ),
    ]
)

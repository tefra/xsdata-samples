from ooxml.models.ct_border_1 import CtBorder1
from ooxml.models.ct_color_2 import CtColor2
from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_doc_defaults import CtDocDefaults
from ooxml.models.ct_fonts_1 import CtFonts1
from ooxml.models.ct_ind import CtInd
from ooxml.models.ct_jc import CtJc
from ooxml.models.ct_language import CtLanguage
from ooxml.models.ct_latent_styles import CtLatentStyles
from ooxml.models.ct_lsd_exception import CtLsdException
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_pbdr import CtPbdr
from ooxml.models.ct_ppr_default import CtPprDefault
from ooxml.models.ct_ppr_general import CtPprGeneral
from ooxml.models.ct_rpr_2 import CtRpr2
from ooxml.models.ct_rpr_default import CtRprDefault
from ooxml.models.ct_shd import CtShd
from ooxml.models.ct_signed_twips_measure import CtSignedTwipsMeasure
from ooxml.models.ct_spacing import CtSpacing
from ooxml.models.ct_string_2 import CtString2
from ooxml.models.ct_style_3 import CtStyle3
from ooxml.models.ct_tab_stop import CtTabStop
from ooxml.models.ct_tabs import CtTabs
from ooxml.models.ct_tbl_cell_mar import CtTblCellMar
from ooxml.models.ct_tbl_pr_base import CtTblPrBase
from ooxml.models.ct_tbl_width import CtTblWidth
from ooxml.models.ct_underline import CtUnderline
from ooxml.models.st_border import StBorder
from ooxml.models.st_hex_color_auto import StHexColorAuto
from ooxml.models.st_hint import StHint
from ooxml.models.st_jc_2 import StJc2
from ooxml.models.st_shd import StShd
from ooxml.models.st_style_type import StStyleType
from ooxml.models.st_tab_jc import StTabJc
from ooxml.models.st_tbl_width import StTblWidth
from ooxml.models.st_underline import StUnderline
from ooxml.models.styles import Styles


obj = Styles(
    doc_defaults=CtDocDefaults(
        r_pr_default=CtRprDefault(
            r_pr=CtRpr2(
                choice=[
                    CtFonts1(
                        ascii='Times New Roman',
                        h_ansi='Times New Roman',
                        east_asia='Times New Roman',
                        cs='Times New Roman'
                    ),
                    CtLanguage(
                        val='en-US',
                        east_asia='en-US',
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
                semi_hidden=False,
                unhide_when_used=False,
                q_format=True
            ),
            CtLsdException(
                name='heading 3',
                ui_priority=9,
                semi_hidden=False,
                unhide_when_used=False,
                q_format=True
            ),
            CtLsdException(
                name='heading 4',
                ui_priority=9,
                semi_hidden=False,
                unhide_when_used=False,
                q_format=True
            ),
            CtLsdException(
                name='heading 5',
                ui_priority=9,
                semi_hidden=False,
                unhide_when_used=False,
                q_format=True
            ),
            CtLsdException(
                name='heading 6',
                ui_priority=9,
                semi_hidden=False,
                unhide_when_used=False,
                q_format=True
            ),
            CtLsdException(
                name='heading 7',
                ui_priority=9,
                semi_hidden=False,
                unhide_when_used=False,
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
                semi_hidden=False,
                unhide_when_used=False,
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
            type_value=StStyleType.PARAGRAPH,
            style_id='Normal',
            default=True
        ),
        CtStyle3(
            name=CtString2(
                val='heading 1'
            ),
            based_on=CtString2(
                val='Normal'
            ),
            next=CtString2(
                val='Normal'
            ),
            q_format=CtOnOff2(

            ),
            p_pr=CtPprGeneral(
                keep_next=CtOnOff2(

                ),
                outline_lvl=CtDecimalNumber(
                    val=0
                )
            ),
            r_pr=CtRpr2(
                choice=[
                    CtFonts1(
                        ascii='Arial',
                        h_ansi='Arial',
                        cs='Arial'
                    ),
                    CtRpr2.B(

                    ),
                    CtRpr2.BCs(

                    ),
                    CtUnderline(
                        val=StUnderline.SINGLE
                    ),
                ]
            ),
            type_value=StStyleType.PARAGRAPH,
            style_id='Heading1'
        ),
        CtStyle3(
            name=CtString2(
                val='heading 2'
            ),
            based_on=CtString2(
                val='Normal'
            ),
            next=CtString2(
                val='Normal'
            ),
            q_format=CtOnOff2(

            ),
            p_pr=CtPprGeneral(
                keep_next=CtOnOff2(

                ),
                outline_lvl=CtDecimalNumber(
                    val=1
                )
            ),
            r_pr=CtRpr2(
                choice=[
                    CtFonts1(
                        ascii='Arial',
                        h_ansi='Arial',
                        cs='Arial'
                    ),
                    CtRpr2.B(

                    ),
                    CtRpr2.BCs(

                    ),
                ]
            ),
            type_value=StStyleType.PARAGRAPH,
            style_id='Heading2'
        ),
        CtStyle3(
            name=CtString2(
                val='heading 3'
            ),
            based_on=CtString2(
                val='Normal'
            ),
            next=CtString2(
                val='Normal'
            ),
            q_format=CtOnOff2(

            ),
            p_pr=CtPprGeneral(
                keep_next=CtOnOff2(

                ),
                outline_lvl=CtDecimalNumber(
                    val=2
                )
            ),
            r_pr=CtRpr2(
                choice=[
                    CtFonts1(
                        ascii='Bookman Old Style',
                        h_ansi='Bookman Old Style',
                        cs='Arial'
                    ),
                    CtRpr2.B(

                    ),
                    CtRpr2.Sz(
                        val=32
                    ),
                ]
            ),
            type_value=StStyleType.PARAGRAPH,
            style_id='Heading3'
        ),
        CtStyle3(
            name=CtString2(
                val='heading 4'
            ),
            based_on=CtString2(
                val='Normal'
            ),
            next=CtString2(
                val='Normal'
            ),
            q_format=CtOnOff2(

            ),
            p_pr=CtPprGeneral(
                keep_next=CtOnOff2(

                ),
                outline_lvl=CtDecimalNumber(
                    val=3
                )
            ),
            r_pr=CtRpr2(
                choice=[
                    CtFonts1(
                        ascii='Bookman Old Style',
                        h_ansi='Bookman Old Style',
                        cs='Arial'
                    ),
                    CtRpr2.BCs(

                    ),
                    CtRpr2.Sz(
                        val=28
                    ),
                ]
            ),
            type_value=StStyleType.PARAGRAPH,
            style_id='Heading4'
        ),
        CtStyle3(
            name=CtString2(
                val='heading 5'
            ),
            based_on=CtString2(
                val='Normal'
            ),
            next=CtString2(
                val='Normal'
            ),
            q_format=CtOnOff2(

            ),
            p_pr=CtPprGeneral(
                keep_next=CtOnOff2(

                ),
                jc=CtJc(
                    val=StJc2.CENTER
                ),
                outline_lvl=CtDecimalNumber(
                    val=4
                )
            ),
            r_pr=CtRpr2(
                choice=[
                    CtFonts1(
                        ascii='Arial',
                        h_ansi='Arial',
                        cs='Arial'
                    ),
                    CtRpr2.B(

                    ),
                    CtRpr2.BCs(

                    ),
                ]
            ),
            type_value=StStyleType.PARAGRAPH,
            style_id='Heading5'
        ),
        CtStyle3(
            name=CtString2(
                val='heading 6'
            ),
            based_on=CtString2(
                val='Normal'
            ),
            next=CtString2(
                val='Normal'
            ),
            q_format=CtOnOff2(

            ),
            p_pr=CtPprGeneral(
                keep_next=CtOnOff2(

                ),
                p_bdr=CtPbdr(
                    top=CtBorder1(
                        val=StBorder.SINGLE,
                        sz=4,
                        space=1
                    ),
                    left=CtBorder1(
                        val=StBorder.SINGLE,
                        sz=4,
                        space=2
                    ),
                    bottom=CtBorder1(
                        val=StBorder.SINGLE,
                        sz=4,
                        space=1
                    ),
                    right=CtBorder1(
                        val=StBorder.SINGLE,
                        sz=4
                    )
                ),
                ind=CtInd(
                    left=360
                ),
                outline_lvl=CtDecimalNumber(
                    val=5
                )
            ),
            r_pr=CtRpr2(
                choice=[
                    CtFonts1(
                        ascii='Arial',
                        h_ansi='Arial',
                        cs='Arial'
                    ),
                    CtRpr2.B(

                    ),
                    CtRpr2.I(

                    ),
                    CtColor2(
                        val=b'3\x99f'
                    ),
                ]
            ),
            type_value=StStyleType.PARAGRAPH,
            style_id='Heading6'
        ),
        CtStyle3(
            name=CtString2(
                val='heading 7'
            ),
            based_on=CtString2(
                val='Normal'
            ),
            next=CtString2(
                val='Normal'
            ),
            q_format=CtOnOff2(

            ),
            p_pr=CtPprGeneral(
                keep_next=CtOnOff2(

                ),
                jc=CtJc(
                    val=StJc2.CENTER
                ),
                outline_lvl=CtDecimalNumber(
                    val=6
                )
            ),
            r_pr=CtRpr2(
                choice=[
                    CtFonts1(
                        ascii='Verdana',
                        h_ansi='Verdana',
                        cs='Arial'
                    ),
                    CtRpr2.B(

                    ),
                    CtRpr2.BCs(

                    ),
                    CtColor2(
                        val=b'\xfff\x00'
                    ),
                    CtRpr2.Sz(
                        val=16
                    ),
                    CtRpr2.SzCs(
                        val=16
                    ),
                ]
            ),
            type_value=StStyleType.PARAGRAPH,
            style_id='Heading7'
        ),
        CtStyle3(
            name=CtString2(
                val='Default Paragraph Font'
            ),
            semi_hidden=CtOnOff2(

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
                val='Title'
            ),
            based_on=CtString2(
                val='Normal'
            ),
            q_format=CtOnOff2(

            ),
            p_pr=CtPprGeneral(
                jc=CtJc(
                    val=StJc2.CENTER
                )
            ),
            r_pr=CtRpr2(
                choice=[
                    CtFonts1(
                        ascii='Arial',
                        h_ansi='Arial',
                        cs='Arial'
                    ),
                    CtRpr2.B(

                    ),
                    CtRpr2.BCs(

                    ),
                ]
            ),
            type_value=StStyleType.PARAGRAPH,
            style_id='Title'
        ),
        CtStyle3(
            name=CtString2(
                val='Hyperlink'
            ),
            based_on=CtString2(
                val='DefaultParagraphFont'
            ),
            semi_hidden=CtOnOff2(

            ),
            r_pr=CtRpr2(
                choice=[
                    CtColor2(
                        val=b'\x00\x00\xff'
                    ),
                    CtUnderline(
                        val=StUnderline.SINGLE
                    ),
                ]
            ),
            type_value=StStyleType.CHARACTER,
            style_id='Hyperlink'
        ),
        CtStyle3(
            name=CtString2(
                val='Normal (Web)'
            ),
            based_on=CtString2(
                val='Normal'
            ),
            semi_hidden=CtOnOff2(

            ),
            p_pr=CtPprGeneral(
                spacing=CtSpacing(
                    before=100,
                    before_autospacing=True,
                    after=100,
                    after_autospacing=True
                )
            ),
            r_pr=CtRpr2(
                choice=[
                    CtColor2(
                        val=b'\x00\x00\x00'
                    ),
                    CtRpr2.Sz(
                        val=24
                    ),
                    CtRpr2.SzCs(
                        val=24
                    ),
                ]
            ),
            type_value=StStyleType.PARAGRAPH,
            style_id='NormalWeb'
        ),
        CtStyle3(
            name=CtString2(
                val='Document Map'
            ),
            based_on=CtString2(
                val='Normal'
            ),
            semi_hidden=CtOnOff2(

            ),
            p_pr=CtPprGeneral(
                shd=CtShd(
                    val=StShd.CLEAR,
                    color=StHexColorAuto.AUTO,
                    fill=b'\x00\x00\x80'
                )
            ),
            r_pr=CtRpr2(
                choice=[
                    CtFonts1(
                        ascii='Tahoma',
                        h_ansi='Tahoma',
                        cs='Tahoma'
                    ),
                ]
            ),
            type_value=StStyleType.PARAGRAPH,
            style_id='DocumentMap'
        ),
        CtStyle3(
            name=CtString2(
                val='Body Text'
            ),
            based_on=CtString2(
                val='Normal'
            ),
            semi_hidden=CtOnOff2(

            ),
            r_pr=CtRpr2(
                choice=[
                    CtFonts1(
                        ascii='Bookman Old Style',
                        h_ansi='Bookman Old Style',
                        cs='Arial'
                    ),
                    CtRpr2.BCs(

                    ),
                    CtRpr2.Sz(
                        val=24
                    ),
                ]
            ),
            type_value=StStyleType.PARAGRAPH,
            style_id='BodyText'
        ),
        CtStyle3(
            name=CtString2(
                val='body'
            ),
            based_on=CtString2(
                val='Normal'
            ),
            p_pr=CtPprGeneral(
                spacing=CtSpacing(
                    before=100,
                    before_autospacing=True,
                    after=100,
                    after_autospacing=True
                )
            ),
            r_pr=CtRpr2(
                choice=[
                    CtFonts1(
                        ascii='Verdana',
                        h_ansi='Verdana'
                    ),
                    CtColor2(
                        val=b'\x00\x00\x00'
                    ),
                    CtRpr2.Sz(
                        val=18
                    ),
                    CtRpr2.SzCs(
                        val=18
                    ),
                ]
            ),
            type_value=StStyleType.PARAGRAPH,
            style_id='body',
            custom_style=True
        ),
        CtStyle3(
            name=CtString2(
                val='header1'
            ),
            based_on=CtString2(
                val='DefaultParagraphFont'
            ),
            r_pr=CtRpr2(
                choice=[
                    CtFonts1(
                        hint=StHint.DEFAULT,
                        ascii='Verdana',
                        h_ansi='Verdana'
                    ),
                    CtRpr2.B(

                    ),
                    CtRpr2.BCs(

                    ),
                    CtColor2(
                        val=b'\x00\x00\x00'
                    ),
                    CtRpr2.Sz(
                        val=20
                    ),
                    CtRpr2.SzCs(
                        val=20
                    ),
                ]
            ),
            type_value=StStyleType.CHARACTER,
            style_id='header1',
            custom_style=True
        ),
        CtStyle3(
            name=CtString2(
                val='date1'
            ),
            based_on=CtString2(
                val='DefaultParagraphFont'
            ),
            r_pr=CtRpr2(
                choice=[
                    CtFonts1(
                        hint=StHint.DEFAULT,
                        ascii='Verdana',
                        h_ansi='Verdana'
                    ),
                    CtRpr2.B(
                        val=False
                    ),
                    CtRpr2.BCs(
                        val=False
                    ),
                    CtColor2(
                        val=b'\x00\x00\x00'
                    ),
                    CtRpr2.Sz(
                        val=16
                    ),
                    CtRpr2.SzCs(
                        val=16
                    ),
                ]
            ),
            type_value=StStyleType.CHARACTER,
            style_id='date1',
            custom_style=True
        ),
        CtStyle3(
            name=CtString2(
                val='Emphasis'
            ),
            based_on=CtString2(
                val='DefaultParagraphFont'
            ),
            q_format=CtOnOff2(

            ),
            r_pr=CtRpr2(
                choice=[
                    CtRpr2.I(

                    ),
                    CtRpr2.ICs(

                    ),
                ]
            ),
            type_value=StStyleType.CHARACTER,
            style_id='Emphasis'
        ),
        CtStyle3(
            name=CtString2(
                val='FollowedHyperlink'
            ),
            based_on=CtString2(
                val='DefaultParagraphFont'
            ),
            semi_hidden=CtOnOff2(

            ),
            r_pr=CtRpr2(
                choice=[
                    CtColor2(
                        val=b'\x80\x00\x80'
                    ),
                    CtUnderline(
                        val=StUnderline.SINGLE
                    ),
                ]
            ),
            type_value=StStyleType.CHARACTER,
            style_id='FollowedHyperlink'
        ),
        CtStyle3(
            name=CtString2(
                val='Subtitle'
            ),
            based_on=CtString2(
                val='Normal'
            ),
            q_format=CtOnOff2(

            ),
            r_pr=CtRpr2(
                choice=[
                    CtFonts1(
                        ascii='Arial Rounded MT Bold',
                        h_ansi='Arial Rounded MT Bold',
                        east_asia='Arial Unicode MS',
                        cs='Arial'
                    ),
                    CtRpr2.I(

                    ),
                    CtRpr2.ICs(

                    ),
                    CtColor2(
                        val=b'\xfff\x00'
                    ),
                    CtRpr2.Sz(
                        val=22
                    ),
                    CtRpr2.SzCs(
                        val=24
                    ),
                ]
            ),
            type_value=StStyleType.PARAGRAPH,
            style_id='Subtitle'
        ),
        CtStyle3(
            name=CtString2(
                val='Body Text 2'
            ),
            based_on=CtString2(
                val='Normal'
            ),
            semi_hidden=CtOnOff2(

            ),
            p_pr=CtPprGeneral(
                shd=CtShd(
                    val=StShd.SOLID,
                    color=b'\xff\xff\xff',
                    fill=b'\xff\xff\xff'
                ),
                jc=CtJc(
                    val=StJc2.RIGHT
                )
            ),
            r_pr=CtRpr2(
                choice=[
                    CtFonts1(
                        ascii='Arial',
                        h_ansi='Arial',
                        cs='Arial'
                    ),
                    CtRpr2.B(

                    ),
                    CtRpr2.BCs(

                    ),
                    CtColor2(
                        val=b'\xff\x00\x00'
                    ),
                    CtRpr2.Sz(
                        val=16
                    ),
                ]
            ),
            type_value=StStyleType.PARAGRAPH,
            style_id='BodyText2'
        ),
        CtStyle3(
            name=CtString2(
                val='Body Text 3'
            ),
            based_on=CtString2(
                val='Normal'
            ),
            semi_hidden=CtOnOff2(

            ),
            p_pr=CtPprGeneral(
                spacing=CtSpacing(
                    after=120
                )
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
            style_id='BodyText3'
        ),
        CtStyle3(
            name=CtString2(
                val='footer'
            ),
            based_on=CtString2(
                val='Normal'
            ),
            semi_hidden=CtOnOff2(

            ),
            p_pr=CtPprGeneral(
                tabs=CtTabs(
                    tab=[
                        CtTabStop(
                            val=StTabJc.CENTER,
                            pos=4320
                        ),
                        CtTabStop(
                            val=StTabJc.RIGHT,
                            pos=8640
                        ),
                    ]
                )
            ),
            type_value=StStyleType.PARAGRAPH,
            style_id='Footer'
        ),
        CtStyle3(
            name=CtString2(
                val='page number'
            ),
            based_on=CtString2(
                val='DefaultParagraphFont'
            ),
            semi_hidden=CtOnOff2(

            ),
            type_value=StStyleType.CHARACTER,
            style_id='PageNumber'
        ),
        CtStyle3(
            name=CtString2(
                val='header'
            ),
            based_on=CtString2(
                val='Normal'
            ),
            semi_hidden=CtOnOff2(

            ),
            p_pr=CtPprGeneral(
                tabs=CtTabs(
                    tab=[
                        CtTabStop(
                            val=StTabJc.CENTER,
                            pos=4320
                        ),
                        CtTabStop(
                            val=StTabJc.RIGHT,
                            pos=8640
                        ),
                    ]
                )
            ),
            type_value=StStyleType.PARAGRAPH,
            style_id='Header'
        ),
        CtStyle3(
            name=CtString2(
                val='caption'
            ),
            based_on=CtString2(
                val='Normal'
            ),
            next=CtString2(
                val='Normal'
            ),
            q_format=CtOnOff2(

            ),
            p_pr=CtPprGeneral(
                jc=CtJc(
                    val=StJc2.CENTER
                )
            ),
            r_pr=CtRpr2(
                choice=[
                    CtFonts1(
                        ascii='Verdana',
                        h_ansi='Verdana',
                        cs='Arial'
                    ),
                    CtRpr2.B(

                    ),
                    CtRpr2.BCs(

                    ),
                    CtColor2(
                        val=b'\xfff\x00'
                    ),
                    CtRpr2.Sz(
                        val=16
                    ),
                    CtRpr2.SzCs(
                        val=16
                    ),
                ]
            ),
            type_value=StStyleType.PARAGRAPH,
            style_id='Caption'
        ),
        CtStyle3(
            name=CtString2(
                val='smallheadred1'
            ),
            based_on=CtString2(
                val='DefaultParagraphFont'
            ),
            r_pr=CtRpr2(
                choice=[
                    CtFonts1(
                        hint=StHint.DEFAULT,
                        ascii='Verdana',
                        h_ansi='Verdana'
                    ),
                    CtRpr2.B(

                    ),
                    CtRpr2.BCs(

                    ),
                    CtColor2(
                        val=b'\xccf\x00'
                    ),
                    CtSignedTwipsMeasure(
                        val=0
                    ),
                    CtRpr2.Sz(
                        val=20
                    ),
                    CtRpr2.SzCs(
                        val=20
                    ),
                ]
            ),
            type_value=StStyleType.CHARACTER,
            style_id='smallheadred1',
            custom_style=True
        ),
        CtStyle3(
            name=CtString2(
                val='Strong'
            ),
            based_on=CtString2(
                val='DefaultParagraphFont'
            ),
            q_format=CtOnOff2(

            ),
            r_pr=CtRpr2(
                choice=[
                    CtRpr2.B(

                    ),
                    CtRpr2.BCs(

                    ),
                ]
            ),
            type_value=StStyleType.CHARACTER,
            style_id='Strong'
        ),
    ]
)

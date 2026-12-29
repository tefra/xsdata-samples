from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_doc_defaults import CtDocDefaults
from ooxml.models.ct_fonts_1 import CtFonts1
from ooxml.models.ct_language import CtLanguage
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_ppr_default import CtPprDefault
from ooxml.models.ct_ppr_general import CtPprGeneral
from ooxml.models.ct_rpr_2 import CtRpr2
from ooxml.models.ct_rpr_default import CtRprDefault
from ooxml.models.ct_spacing import CtSpacing
from ooxml.models.ct_string_2 import CtString2
from ooxml.models.ct_style_3 import CtStyle3
from ooxml.models.ct_tbl_cell_mar import CtTblCellMar
from ooxml.models.ct_tbl_pr_base import CtTblPrBase
from ooxml.models.ct_tbl_width import CtTblWidth
from ooxml.models.st_style_type import StStyleType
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
                        east_asia_theme=StTheme.MINOR_HANSI,
                        cstheme=StTheme.MINOR_BIDI
                    ),
                    CtRpr2.Sz(
                        val=22
                    ),
                    CtRpr2.SzCs(
                        val=22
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
            p_pr=CtPprGeneral(
                spacing=CtSpacing(
                    after=160,
                    line=259
                )
            )
        )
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
    ]
)

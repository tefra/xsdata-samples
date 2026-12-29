from ooxml.models.ct_border_2 import CtBorder2
from ooxml.models.ct_border_pr import CtBorderPr
from ooxml.models.ct_borders import CtBorders
from ooxml.models.ct_cell_alignment import CtCellAlignment
from ooxml.models.ct_cell_style import CtCellStyle
from ooxml.models.ct_cell_style_xfs import CtCellStyleXfs
from ooxml.models.ct_cell_styles import CtCellStyles
from ooxml.models.ct_cell_xfs import CtCellXfs
from ooxml.models.ct_color_3 import CtColor3
from ooxml.models.ct_dxfs import CtDxfs
from ooxml.models.ct_fill_1 import CtFill1
from ooxml.models.ct_fills import CtFills
from ooxml.models.ct_font_2 import CtFont2
from ooxml.models.ct_font_family_2 import CtFontFamily2
from ooxml.models.ct_font_name import CtFontName
from ooxml.models.ct_font_scheme_2 import CtFontScheme2
from ooxml.models.ct_font_size import CtFontSize
from ooxml.models.ct_fonts_2 import CtFonts2
from ooxml.models.ct_int_property import CtIntProperty
from ooxml.models.ct_pattern_fill import CtPatternFill
from ooxml.models.ct_table_styles import CtTableStyles
from ooxml.models.ct_xf import CtXf
from ooxml.models.st_font_scheme import StFontScheme
from ooxml.models.st_pattern_type import StPatternType
from ooxml.models.st_vertical_alignment_2 import StVerticalAlignment2
from ooxml.models.style_sheet import StyleSheet


obj = StyleSheet(
    fonts=CtFonts2(
        font=[
            CtFont2(
                choice=[
                    CtFontSize(
                        val=11.0
                    ),
                    CtColor3(
                        theme=1
                    ),
                    CtFontName(
                        val='宋体'
                    ),
                    CtFontFamily2(
                        val=2
                    ),
                    CtIntProperty(
                        val=134
                    ),
                    CtFontScheme2(
                        val=StFontScheme.MINOR
                    ),
                ]
            ),
            CtFont2(
                choice=[
                    CtFontSize(
                        val=9.0
                    ),
                    CtFontName(
                        val='宋体'
                    ),
                    CtFontFamily2(
                        val=2
                    ),
                    CtIntProperty(
                        val=134
                    ),
                    CtFontScheme2(
                        val=StFontScheme.MINOR
                    ),
                ]
            ),
        ],
        count=2
    ),
    fills=CtFills(
        fill=[
            CtFill1(
                pattern_fill_or_gradient_fill=CtPatternFill(
                    pattern_type=StPatternType.NONE
                )
            ),
            CtFill1(
                pattern_fill_or_gradient_fill=CtPatternFill(
                    pattern_type=StPatternType.GRAY125
                )
            ),
        ],
        count=2
    ),
    borders=CtBorders(
        border=[
            CtBorder2(
                left=CtBorderPr(

                ),
                right=CtBorderPr(

                ),
                top=CtBorderPr(

                ),
                bottom=CtBorderPr(

                ),
                diagonal=CtBorderPr(

                )
            ),
        ],
        count=1
    ),
    cell_style_xfs=CtCellStyleXfs(
        xf=[
            CtXf(
                alignment=CtCellAlignment(
                    vertical=StVerticalAlignment2.CENTER
                ),
                num_fmt_id=0,
                font_id=0,
                fill_id=0,
                border_id=0
            ),
        ],
        count=1
    ),
    cell_xfs=CtCellXfs(
        xf=[
            CtXf(
                alignment=CtCellAlignment(
                    vertical=StVerticalAlignment2.CENTER
                ),
                num_fmt_id=0,
                font_id=0,
                fill_id=0,
                border_id=0,
                xf_id=0
            ),
        ],
        count=1
    ),
    cell_styles=CtCellStyles(
        cell_style=[
            CtCellStyle(
                name='常规',
                xf_id=0,
                builtin_id=0
            ),
        ],
        count=1
    ),
    dxfs=CtDxfs(
        count=0
    ),
    table_styles=CtTableStyles(
        count=0,
        default_table_style='TableStyleMedium9',
        default_pivot_style='PivotStyleLight16'
    )
)

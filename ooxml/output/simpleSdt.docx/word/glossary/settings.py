from ooxml.models.ct_break_bin import CtBreakBin
from ooxml.models.ct_break_bin_sub import CtBreakBinSub
from ooxml.models.ct_character_spacing import CtCharacterSpacing
from ooxml.models.ct_color_scheme_mapping import CtColorSchemeMapping
from ooxml.models.ct_compat import CtCompat
from ooxml.models.ct_decimal_number import CtDecimalNumber
from ooxml.models.ct_doc_rsids import CtDocRsids
from ooxml.models.ct_language import CtLanguage
from ooxml.models.ct_lim_loc import CtLimLoc
from ooxml.models.ct_long_hex_number import CtLongHexNumber
from ooxml.models.ct_omath_jc import CtOmathJc
from ooxml.models.ct_on_off_1 import CtOnOff1
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_string_1 import CtString1
from ooxml.models.ct_string_2 import CtString2
from ooxml.models.ct_twips_measure_1 import CtTwipsMeasure1
from ooxml.models.ct_twips_measure_2 import CtTwipsMeasure2
from ooxml.models.ct_view import CtView
from ooxml.models.math_pr import MathPr
from ooxml.models.settings import Settings
from ooxml.models.st_break_bin import StBreakBin
from ooxml.models.st_break_bin_sub import StBreakBinSub
from ooxml.models.st_character_spacing import StCharacterSpacing
from ooxml.models.st_jc_1 import StJc1
from ooxml.models.st_lim_loc import StLimLoc
from ooxml.models.st_on_off1 import StOnOff1
from ooxml.models.st_view import StView
from ooxml.models.st_wml_color_scheme_index import StWmlColorSchemeIndex


obj = Settings(
    view=CtView(
        val=StView.NORMAL
    ),
    borders_do_not_surround_header=CtOnOff2(

    ),
    borders_do_not_surround_footer=CtOnOff2(

    ),
    default_tab_stop=CtTwipsMeasure2(
        val=420
    ),
    drawing_grid_vertical_spacing=CtTwipsMeasure2(
        val=156
    ),
    display_horizontal_drawing_grid_every=CtDecimalNumber(
        val=0
    ),
    display_vertical_drawing_grid_every=CtDecimalNumber(
        val=2
    ),
    character_spacing_control=CtCharacterSpacing(
        val=StCharacterSpacing.COMPRESS_PUNCTUATION
    ),
    compat=CtCompat(
        space_for_ul=CtOnOff2(

        ),
        balance_single_byte_double_byte_width=CtOnOff2(

        ),
        do_not_leave_backslash_alone=CtOnOff2(

        ),
        ul_trail_space=CtOnOff2(

        ),
        do_not_expand_shift_return=CtOnOff2(

        ),
        adjust_line_height_in_table=CtOnOff2(

        ),
        use_felayout=CtOnOff2(

        )
    ),
    rsids=CtDocRsids(
        rsid_root=CtLongHexNumber(
            val=b'\x00\x14i\xa6'
        ),
        rsid=[
            CtLongHexNumber(
                val=b'\x00\x14i\xa6'
            ),
            CtLongHexNumber(
                val=b'\x00\xdd[\xb4'
            ),
        ]
    ),
    math_pr=MathPr(
        math_font=CtString1(
            val='Cambria Math'
        ),
        brk_bin=CtBreakBin(
            val=StBreakBin.BEFORE
        ),
        brk_bin_sub=CtBreakBinSub(
            val=StBreakBinSub.HYPHEN_MINUS_HYPHEN_MINUS
        ),
        small_frac=CtOnOff1(
            val=StOnOff1.OFF
        ),
        disp_def=CtOnOff1(

        ),
        l_margin=CtTwipsMeasure1(
            val=0
        ),
        r_margin=CtTwipsMeasure1(
            val=0
        ),
        def_jc=CtOmathJc(
            val=StJc1.CENTER_GROUP
        ),
        wrap_indent_or_wrap_right=CtTwipsMeasure1(
            val=1440
        ),
        int_lim=CtLimLoc(
            val=StLimLoc.SUB_SUP
        ),
        nary_lim=CtLimLoc(
            val=StLimLoc.UND_OVR
        )
    ),
    theme_font_lang=CtLanguage(
        val='en-US',
        east_asia='zh-CN'
    ),
    clr_scheme_mapping=CtColorSchemeMapping(
        bg1=StWmlColorSchemeIndex.LIGHT1,
        t1=StWmlColorSchemeIndex.DARK1,
        bg2=StWmlColorSchemeIndex.LIGHT2,
        t2=StWmlColorSchemeIndex.DARK2,
        accent1=StWmlColorSchemeIndex.ACCENT1,
        accent2=StWmlColorSchemeIndex.ACCENT2,
        accent3=StWmlColorSchemeIndex.ACCENT3,
        accent4=StWmlColorSchemeIndex.ACCENT4,
        accent5=StWmlColorSchemeIndex.ACCENT5,
        accent6=StWmlColorSchemeIndex.ACCENT6,
        hyperlink=StWmlColorSchemeIndex.HYPERLINK,
        followed_hyperlink=StWmlColorSchemeIndex.FOLLOWED_HYPERLINK
    ),
    decimal_symbol=CtString2(
        val='.'
    ),
    list_separator=CtString2(
        val=','
    )
)

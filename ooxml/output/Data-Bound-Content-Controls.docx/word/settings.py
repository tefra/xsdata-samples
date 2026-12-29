from ooxml.models.ct_break_bin import CtBreakBin
from ooxml.models.ct_break_bin_sub import CtBreakBinSub
from ooxml.models.ct_character_spacing import CtCharacterSpacing
from ooxml.models.ct_color_scheme_mapping import CtColorSchemeMapping
from ooxml.models.ct_compat import CtCompat
from ooxml.models.ct_doc_rsids import CtDocRsids
from ooxml.models.ct_id_map import CtIdMap
from ooxml.models.ct_language import CtLanguage
from ooxml.models.ct_lim_loc import CtLimLoc
from ooxml.models.ct_long_hex_number import CtLongHexNumber
from ooxml.models.ct_omath_jc import CtOmathJc
from ooxml.models.ct_on_off_1 import CtOnOff1
from ooxml.models.ct_proof import CtProof
from ooxml.models.ct_shape_defaults_1 import CtShapeDefaults1
from ooxml.models.ct_string_1 import CtString1
from ooxml.models.ct_string_2 import CtString2
from ooxml.models.ct_twips_measure_1 import CtTwipsMeasure1
from ooxml.models.ct_twips_measure_2 import CtTwipsMeasure2
from ooxml.models.ct_zoom import CtZoom
from ooxml.models.math_pr import MathPr
from ooxml.models.settings import Settings
from ooxml.models.shapedefaults import Shapedefaults
from ooxml.models.shapelayout import Shapelayout
from ooxml.models.st_break_bin import StBreakBin
from ooxml.models.st_break_bin_sub import StBreakBinSub
from ooxml.models.st_character_spacing import StCharacterSpacing
from ooxml.models.st_ext import StExt
from ooxml.models.st_jc_1 import StJc1
from ooxml.models.st_lim_loc import StLimLoc
from ooxml.models.st_on_off1 import StOnOff1
from ooxml.models.st_proof import StProof
from ooxml.models.st_wml_color_scheme_index import StWmlColorSchemeIndex


obj = Settings(
    zoom=CtZoom(
        percent=100
    ),
    proof_state=CtProof(
        spelling=StProof.CLEAN,
        grammar=StProof.CLEAN
    ),
    default_tab_stop=CtTwipsMeasure2(
        val=720
    ),
    character_spacing_control=CtCharacterSpacing(
        val=StCharacterSpacing.DO_NOT_COMPRESS
    ),
    compat=CtCompat(

    ),
    rsids=CtDocRsids(
        rsid_root=CtLongHexNumber(
            val=b'\x00\xe8P\xcc'
        ),
        rsid=[
            CtLongHexNumber(
                val=b'\x00.v\xbf'
            ),
            CtLongHexNumber(
                val=b'\x004.\xc5'
            ),
            CtLongHexNumber(
                val=b'\x00n%I'
            ),
            CtLongHexNumber(
                val=b'\x00{\x160'
            ),
            CtLongHexNumber(
                val=b'\x00\xa59\xc5'
            ),
            CtLongHexNumber(
                val=b'\x00\xb2jd'
            ),
            CtLongHexNumber(
                val=b'\x00\xe8P\xcc'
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
        val='en-US'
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
    shape_defaults=CtShapeDefaults1(
        schemas_microsoft_com_office_office_element=[
            Shapedefaults(
                ext=StExt.EDIT,
                spidmax=4098
            ),
            Shapelayout(
                idmap=CtIdMap(
                    ext=StExt.EDIT,
                    data='1'
                ),
                ext=StExt.EDIT
            ),
        ]
    ),
    decimal_symbol=CtString2(
        val='.'
    ),
    list_separator=CtString2(
        val=','
    )
)

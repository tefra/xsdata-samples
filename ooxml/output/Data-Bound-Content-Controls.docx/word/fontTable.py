from ooxml.models.ct_charset import CtCharset
from ooxml.models.ct_font_1 import CtFont1
from ooxml.models.ct_font_family_1 import CtFontFamily1
from ooxml.models.ct_font_sig import CtFontSig
from ooxml.models.ct_on_off_2 import CtOnOff2
from ooxml.models.ct_panose import CtPanose
from ooxml.models.ct_pitch import CtPitch
from ooxml.models.fonts import Fonts
from ooxml.models.st_font_family import StFontFamily
from ooxml.models.st_pitch import StPitch


obj = Fonts(
    font=[
        CtFont1(
            panose1=CtPanose(
                val=b'\x02\x0f\x05\x02\x02\x02\x04\x03\x02\x04'
            ),
            charset=CtCharset(
                val=b'\x00'
            ),
            family=CtFontFamily1(
                val=StFontFamily.SWISS
            ),
            pitch=CtPitch(
                val=StPitch.VARIABLE
            ),
            sig=CtFontSig(
                usb0=b'\xa0\x00\x02\xef',
                usb1=b'@\x00 {',
                usb2=b'\x00\x00\x00\x00',
                usb3=b'\x00\x00\x00\x00',
                csb0=b'\x00\x00\x00\x9f',
                csb1=b'\x00\x00\x00\x00'
            ),
            name='Calibri'
        ),
        CtFont1(
            panose1=CtPanose(
                val=b'\x02\x02\x06\x03\x05\x04\x05\x02\x03\x04'
            ),
            charset=CtCharset(
                val=b'\x00'
            ),
            family=CtFontFamily1(
                val=StFontFamily.ROMAN
            ),
            pitch=CtPitch(
                val=StPitch.VARIABLE
            ),
            sig=CtFontSig(
                usb0=b'\xe0\x00*\xef',
                usb1=b'\xc0\x00xA',
                usb2=b'\x00\x00\x00\t',
                usb3=b'\x00\x00\x00\x00',
                csb0=b'\x00\x00\x01\xff',
                csb1=b'\x00\x00\x00\x00'
            ),
            name='Times New Roman'
        ),
        CtFont1(
            panose1=CtPanose(
                val=b'\x02\x0b\x06\x04\x03\x05\x04\x04\x02\x04'
            ),
            charset=CtCharset(
                val=b'\x00'
            ),
            family=CtFontFamily1(
                val=StFontFamily.SWISS
            ),
            not_true_type=CtOnOff2(

            ),
            pitch=CtPitch(
                val=StPitch.VARIABLE
            ),
            sig=CtFontSig(
                usb0=b'\x00\x00\x00\x03',
                usb1=b'\x00\x00\x00\x00',
                usb2=b'\x00\x00\x00\x00',
                usb3=b'\x00\x00\x00\x00',
                csb0=b'\x00\x00\x00\x01',
                csb1=b'\x00\x00\x00\x00'
            ),
            name='Tahoma'
        ),
        CtFont1(
            panose1=CtPanose(
                val=b'\x02\x04\x05\x03\x05\x04\x06\x03\x02\x04'
            ),
            charset=CtCharset(
                val=b'\x00'
            ),
            family=CtFontFamily1(
                val=StFontFamily.ROMAN
            ),
            pitch=CtPitch(
                val=StPitch.VARIABLE
            ),
            sig=CtFontSig(
                usb0=b'\xa0\x00\x02\xef',
                usb1=b'@\x00\x00K',
                usb2=b'\x00\x00\x00\x00',
                usb3=b'\x00\x00\x00\x00',
                csb0=b'\x00\x00\x00\x9f',
                csb1=b'\x00\x00\x00\x00'
            ),
            name='Cambria'
        ),
    ]
)

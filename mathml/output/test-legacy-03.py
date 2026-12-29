from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Mglyph
from mathml.models.org.w3.pkg_1998.math.math_ml import MglyphDeprecatedattributesMathvariant
from mathml.models.org.w3.pkg_1998.math.math_ml import Mi


obj = Math(
    choice=[
        Mi(
            content=[
                Mglyph(
                    index=65,
                    mathvariant=MglyphDeprecatedattributesMathvariant.BOLD,
                    fontfamily='Times'
                ),
            ]
        ),
    ]
)

from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Mi
from mathml.models.org.w3.pkg_1998.math.math_ml import SemanticsSemantics


obj = Math(
    choice=[
        SemanticsSemantics(
            choice=Mi(
                content=[
                    'x',
                ]
            ),
            definition_url='http://example.com'
        ),
    ]
)

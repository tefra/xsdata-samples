# [SDMX-ML](https://github.com/sdmx-twg/sdmx-ml) messages specifications

## Notes

- The suite is using (abusing) restrictions extensively
- The default structure style is causing circular imports errors, switched to `clusters`
- Enumerations extensions are not really supported in python, the mypy `assignment`
  check is off for the four modules that need them
- It suffers from
  [variance](https://mypy.readthedocs.io/en/stable/common_issues.html#variance) issues
  but enabling frozen dataclasses resolves this
- Two of the original samples fail the schema validation and we skip them

```console
SKIPPED [1] sdmx_ml/test_bindings.py:42: Original xml fails validation: Data - Complex Data Attributes/ECB_EXR_CA.xml
SKIPPED [1] sdmx_ml/test_bindings.py:42: Original xml fails validation: Data - Simple Data Attributes/ECB_EXR.xml
```

## Invoke Commands

```console
$ inv sdmx-ml.build
$ inv sdmx-ml.test
$ inv sdmx-ml.mypy
```

import inspect

import pytest

from importlinter.application.use_cases import _get_built_in_contract_types


@pytest.mark.parametrize(
    "contract_class",
    [contract_class for _, contract_class in _get_built_in_contract_types()],
)
def test_check_accepts_arbitrary_keyword_arguments(contract_class):
    parameters = inspect.signature(contract_class.check).parameters.values()

    assert any(parameter.kind is inspect.Parameter.VAR_KEYWORD for parameter in parameters)

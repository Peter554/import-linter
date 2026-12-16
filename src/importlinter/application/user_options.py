import dataclasses
from typing import Any


class InvalidUserOptions(Exception):
    pass


@dataclasses.dataclass(frozen=True)
class UserOptions:
    """
    Configuration supplied by the end user.
    """

    session_options: dict[str, Any]
    """
    General options relating to the running of the linter.
    """

    contracts_options: list[dict[str, Any]]
    """
    List of the options that will be used to build the contracts.
    """

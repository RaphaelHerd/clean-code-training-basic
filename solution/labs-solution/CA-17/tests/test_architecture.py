"""Architecture tests: enforce Clean Architecture dependency rules on every test run."""

import pytest
from pytestarch import Rule, get_evaluable_architecture

PROJECT_ROOT = "."        # run pytest from solution/
MODULE_PATH = "shopfast"  # the package under test


@pytest.fixture(scope="module")
def architecture():
    """Load the shopfast package structure for rule evaluation."""
    return get_evaluable_architecture(PROJECT_ROOT, MODULE_PATH)


def test_entities_do_not_depend_on_infrastructure(architecture):
    """Entities must never import from infrastructure."""
    rule = (
        Rule()
        .modules_that()
        .are_sub_modules_of("shopfast.entities")
        .should_not()
        .import_modules_that()
        .are_sub_modules_of("shopfast.infrastructure")
    )
    rule.assert_applies(architecture)


def test_entities_do_not_depend_on_use_cases(architecture):
    """Entities must never import from use_cases."""
    rule = (
        Rule()
        .modules_that()
        .are_sub_modules_of("shopfast.entities")
        .should_not()
        .import_modules_that()
        .are_sub_modules_of("shopfast.use_cases")
    )
    rule.assert_applies(architecture)


def test_use_cases_do_not_depend_on_infrastructure(architecture):
    """Use cases must never import from infrastructure."""
    rule = (
        Rule()
        .modules_that()
        .are_sub_modules_of("shopfast.use_cases")
        .should_not()
        .import_modules_that()
        .are_sub_modules_of("shopfast.infrastructure")
    )
    rule.assert_applies(architecture)


def test_gateways_do_not_depend_on_infrastructure(architecture):
    """Gateways must never import from infrastructure."""
    rule = (
        Rule()
        .modules_that()
        .are_sub_modules_of("shopfast.gateways")
        .should_not()
        .import_modules_that()
        .are_sub_modules_of("shopfast.infrastructure")
    )
    rule.assert_applies(architecture)


def test_entities_do_not_depend_on_gateways(architecture):
    """Entities must never import from gateways."""
    rule = (
        Rule()
        .modules_that()
        .are_sub_modules_of("shopfast.entities")
        .should_not()
        .import_modules_that()
        .are_sub_modules_of("shopfast.gateways")
    )
    rule.assert_applies(architecture)


def test_use_cases_do_not_depend_on_gateways(architecture):
    """Use cases must never import from gateways."""
    rule = (
        Rule()
        .modules_that()
        .are_sub_modules_of("shopfast.use_cases")
        .should_not()
        .import_modules_that()
        .are_sub_modules_of("shopfast.gateways")
    )
    rule.assert_applies(architecture)

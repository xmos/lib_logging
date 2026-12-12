# Copyright 2015-2026 XMOS LIMITED.
# This Software is subject to the terms of the XMOS Public Licence: Version 1.

from pathlib import Path

import pytest

import Pyxsim
from Pyxsim.testers import AssertiveComparisonTester

TESTS_DIR = Path(__file__).parent

APPS = ["debug_printf_test", "debug_printf_conf_test", "debug_printf_cpp_test"]

# XC sources are built only for XS (CMake option LOGGING_BUILD_XC_TESTS), so the
# XC test runs when its application has been built.
XC_APP = "debug_printf_xc_test"


def xe_path(app):
    return TESTS_DIR / app / "bin" / f"{app}.xe"


@pytest.mark.parametrize("app", APPS + ([XC_APP] if xe_path(XC_APP).exists() else []))
def test_debug_printf(app, capfd):
    """Run a built test application in xsim and compare its output with <app>.expect."""
    xe = xe_path(app)
    assert xe.exists(), f"{xe} has not been built"

    tester = AssertiveComparisonTester(
        str(TESTS_DIR / f"{app}.expect"), regexp=False, ordered=True
    )
    assert Pyxsim.run(xe, tester, capfd=capfd)

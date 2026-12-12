lib_logging change log
======================

UNRELEASED
----------

  * ADDED: Optional ``logging_conf.h`` application configuration header.
    ``debug_conf.h`` remains supported.
  * FIXED: Warning when passing a string literal to ``debug_printf()`` from
    C++. The format string parameter is now ``const``.
  * CHANGED: Tests run through Pyxsim from test_support.

3.5.0
-----

  * CHANGED: Removed unused "print.h" header.
  * CHANGED: Replaced ".xc" files with ".c" files.
  * CHANGED: Updated tests to use Pytest framework and xsim.
  * CHANGED: Library now builds with -Werror.
  * FIXED: Compiler warnings when building with VX4 tools.

3.4.0
-----

  * CHANGED: Renamed application note "AN00239" to example "app_debug_unit",
    merged app-note documentation into library documentation.

3.3.2
-----

  * FIXED:     Fixed type conversion warnings

3.3.1
-----

  * CHANGED:   Documentation updates

3.3.0
-----

  * CHANGED:   Build applications using XCommon CMake instead of XCommon

3.2.0
-----

  * ADDED:     Support for XCommon CMake build system

3.1.1
-----

  * CHANGED:   Jenkinsfile used for CI

3.1.0
-----

  * CHANGED:   Use XMOS Public Licence Version 1

3.0.2
-----

  * REMOVED:   Not necessary cpanfile

3.0.1
-----

  * CHANGED:   Pin Python package versions

3.0.0
-----

  * CHANGED:   Build files updated to support new "xcommon" behaviour in xwaf.

2.1.1
-----

  * CHANGED:   Test runner script now terminates correctly on Windows

2.1.0
-----

  * ADDED:     Now supports the %p format specifier
  * CHANGED:   Ignore the case of the format specifiers
  * CHANGED:   Ignore padding and alignment characters

2.0.1
-----

  * CHANGED:   Update to source code license and copyright

2.0.0
-----

  * CHANGED:   Restructured library


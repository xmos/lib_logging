// Copyright 2026 XMOS LIMITED.
// This Software is subject to the terms of the XMOS Public Licence: Version 1.

#include <debug_print.h>

int main()
{
    const char *language = "C++";
    debug_printf("%s logging: %d\n", language, 42);
    return 0;
}

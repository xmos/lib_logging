// Copyright 2026 XMOS LIMITED.
// This Software is subject to the terms of the XMOS Public Licence: Version 1.

void logging_conf_unit_print(void);
void debug_conf_unit_print(void);
void default_unit_print(void);

int main(void)
{
    logging_conf_unit_print();
    debug_conf_unit_print();
    default_unit_print();  // Prints nothing: its unit is not enabled.
    return 0;
}

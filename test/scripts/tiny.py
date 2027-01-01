"""
SPDX-FileCopyrightText: 2022 wingdeans <wingdeans@protonmail.com>
SPDX-FileCopyrightText: 2026 kazarmy <kazarmy@gmail.com>
SPDX-License-Identifier: LGPL-3.0-only
"""

import rizin
from rizin import RZ_CORE_CMD_EXIT as CMD_EXIT, RZ_LOGLVL_ERROR as LOGLVL_ERROR
from sys import argv

core = rizin.RzCore()
config = core.config

config.set_integer("log.level", LOGLVL_ERROR)
core.file_open_load("bins/elf/analysis/tiny.elf")
config.reset("log.level")

print(f"Loaded {len(core.files)} file(s)")
for i, corefile in enumerate(core.files):
    print(f"Corefile #{i + 1} has {len(corefile.binfiles)} binfile(s)")
    for binfile in corefile.binfiles:
        print(f" * {binfile.file} {binfile.size}")

while core.flush(input(core.build_prompt())) != CMD_EXIT:
    pass

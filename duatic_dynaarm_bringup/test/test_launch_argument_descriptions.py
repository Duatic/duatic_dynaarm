# Copyright 2026 Duatic AG
#
# Redistribution and use in source and binary forms, with or without modification, are permitted provided that
# the following conditions are met:
#
# 1. Redistributions of source code must retain the above copyright notice, this list of conditions, and
#    the following disclaimer.
#
# 2. Redistributions in binary form must reproduce the above copyright notice, this list of conditions, and
#    the following disclaimer in the documentation and/or other materials provided with the distribution.
#
# 3. Neither the name of the copyright holder nor the names of its contributors may be used to endorse or
#    promote products derived from this software without specific prior written permission.
#
# THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS" AND ANY EXPRESS OR IMPLIED
# WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A
# PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR
# ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED
# TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION)
# HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING
# NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE
# POSSIBILITY OF SUCH DAMAGE.

"""The UI titles each launch argument with the first sentence of its description."""

import ast
import pathlib
import re

import pytest

LAUNCH_DIR = pathlib.Path(__file__).resolve().parent.parent / "launch"
# The files the UI starts a robot with, one per mode.
ENTRY_FILES = [LAUNCH_DIR / f"{mode}.launch.py" for mode in ("mock", "real", "sim")]
TITLE_MAX = 60


def declared_arguments(path):
    for node in ast.walk(ast.parse(path.read_text())):
        callee = getattr(node, "func", None)
        if (
            isinstance(node, ast.Call)
            and getattr(callee, "id", getattr(callee, "attr", None)) == "DeclareLaunchArgument"
        ):
            name = ast.unparse(node.args[0]) if node.args else "?"
            description = next((k.value for k in node.keywords if k.arg == "description"), None)
            yield f"{path.name}:{name}", description


def title_of(description):
    """The first sentence, cut the way the UI cuts it: at a full stop followed by a capital letter."""
    split = re.match(r"^(.+?)\.\s+(?=[A-Z])", description)
    return split.group(1) if split else description.rstrip(".")


ARGUMENTS = [
    argument for path in ENTRY_FILES if path.exists() for argument in declared_arguments(path)
]


def test_there_are_launch_arguments_to_check():
    assert ARGUMENTS


@pytest.mark.parametrize("where,description", ARGUMENTS, ids=[where for where, _ in ARGUMENTS])
def test_a_description_opens_with_a_short_title(where, description):
    text = (
        description.value.strip()
        if isinstance(description, ast.Constant) and isinstance(description.value, str)
        else ""
    )
    assert text, f"{where} needs a description as a string literal"
    title = title_of(text)
    assert (
        len(title) <= TITLE_MAX
    ), f"{where}: the first sentence '{title}' is over {TITLE_MAX} characters"

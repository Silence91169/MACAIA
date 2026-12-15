import subprocess

import pytest

from skills.apps import close_app, is_valid_app_name, open_app


class Recorder:
    def __init__(self, returncode=0):
        self.calls = []
        self.returncode = returncode

    def __call__(self, argv, **kwargs):
        self.calls.append(argv)
        return subprocess.CompletedProcess(argv, self.returncode, "", "")


@pytest.mark.parametrize("name", ["Safari", "Visual Studio Code", "Notes", "Microsoft Word", "App-2"])
def test_valid_names(name):
    assert is_valid_app_name(name)


@pytest.mark.parametrize(
    "name",
    ["", ".", "-a", "Safari; rm -rf ~", 'x" & do shell script "id', "a" * 65, None, 42, " Safari"],
)
def test_invalid_names_rejected(name):
    assert not is_valid_app_name(name)


def test_open_passes_name_as_single_argument():
    run = Recorder()
    assert open_app("Safari", run=run) == "Opening Safari"
    assert run.calls == [["open", "-a", "Safari"]]


def test_close_uses_graceful_quit_not_pkill():
    run = Recorder()
    assert close_app("Notes", run=run) == "Closing Notes"
    argv = run.calls[0]
    assert argv[0] == "osascript" and argv[-1] == "Notes"
    assert "pkill" not in argv


def test_rejected_names_never_reach_the_system():
    run = Recorder()
    assert close_app(".", run=run).startswith("Refused")
    assert open_app("Safari; id", run=run).startswith("Refused")
    assert run.calls == []


def test_failure_is_reported():
    assert open_app("Nope", run=Recorder(returncode=1)) == "Could not open Nope."

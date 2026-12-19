from secretshield.__main__ import main
from tests.fakes import fake_aws_key


def test_exit_1_when_secret_found_and_output_is_redacted(tmp_path, capsys):
    (tmp_path / "settings.py").write_text(f'KEY = "{fake_aws_key()}"\n', encoding="utf-8")
    assert main(["scan", str(tmp_path)]) == 1
    out = capsys.readouterr().out
    assert "[CRITICAL] aws-access-key" in out
    assert "settings.py" in out
    assert fake_aws_key() not in out  # golden rule: never print the real secret


def test_exit_0_when_clean(tmp_path, capsys):
    (tmp_path / "app.py").write_text("print('hi')\n", encoding="utf-8")
    assert main(["scan", str(tmp_path)]) == 0
    assert "No secrets found" in capsys.readouterr().out


def test_exit_2_when_folder_missing(tmp_path, capsys):
    assert main(["scan", str(tmp_path / "does-not-exist")]) == 2
    assert "not a folder" in capsys.readouterr().err

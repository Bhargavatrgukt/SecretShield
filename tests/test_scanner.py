from secretshield.rules import load_rules
from secretshield.scanner import scan_folder
from tests.fakes import fake_aws_key

RULES = load_rules()


def test_finds_secret_with_file_and_line(tmp_path):
    (tmp_path / "config.py").write_text(
        "DEBUG = True\n" f'AWS_KEY = "{fake_aws_key()}"\n', encoding="utf-8"
    )
    [finding] = scan_folder(tmp_path, RULES)
    assert finding.file == "config.py"
    assert finding.line == 2
    assert finding.rule_id == "aws-access-key"
    assert fake_aws_key() not in finding.redacted


def test_clean_folder_has_no_findings(tmp_path):
    (tmp_path / "app.py").write_text("print('hello')\n", encoding="utf-8")
    assert scan_folder(tmp_path, RULES) == []


def test_scans_subfolders(tmp_path):
    (tmp_path / "src" / "deep").mkdir(parents=True)
    (tmp_path / "src" / "deep" / "x.env").write_text(fake_aws_key(), encoding="utf-8")
    [finding] = scan_folder(tmp_path, RULES)
    assert finding.file == "src/deep/x.env"


def test_skips_binary_files(tmp_path):
    (tmp_path / "image.bin").write_bytes(b"\x00\x01" + fake_aws_key().encode())
    assert scan_folder(tmp_path, RULES) == []


def test_skips_git_and_venv_folders(tmp_path):
    for skipped in (".git", ".venv"):
        (tmp_path / skipped).mkdir()
        (tmp_path / skipped / "file.txt").write_text(fake_aws_key(), encoding="utf-8")
    assert scan_folder(tmp_path, RULES) == []

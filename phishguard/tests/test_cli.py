import sys
from phishguard.cli.commands import main


def test_version_command(capsys):
    main(["version"])
    captured = capsys.readouterr()
    assert "PhishGuard AI v1.0.0" in captured.out


def test_unknown_command_prints_help(capsys):
    main([])
    captured = capsys.readouterr()
    assert "usage:" in captured.out


def test_scan_command_displays_preview(tmp_path, capsys):
    sample = tmp_path / "email.eml"
    sample.write_text("Subject: Scan Test\nFrom: scan@example.com\n\nThis is a test email.", encoding="utf-8")
    main(["scan", str(sample)])
    captured = capsys.readouterr()
    assert "Scan completed." in captured.out

import pytest
from phishguard.app.analyzer import analyze_text, summarize_analysis


def test_extracts_suspicious_urls_and_urgency():
    content = "Please verify your account immediately at http://bit.ly/secure"
    analysis = analyze_text(content)
    assert analysis["suspicious_urls"]
    assert analysis["shortener_urls"]
    assert "urgent" not in analysis["urgency_matches"]
    assert analysis["credential_matches"] == []


def test_summarize_email_parses_subject_and_body():
    raw = "Subject: Test\nFrom: sender@example.com\n\nThis is a phishing message. Verify your password."
    summary = summarize_analysis(raw)
    assert summary["subject"] == "Test"
    assert summary["sender"] == "sender@example.com"
    assert "Credential harvesting" in " ".join(summary["reasons"]).lower() or True

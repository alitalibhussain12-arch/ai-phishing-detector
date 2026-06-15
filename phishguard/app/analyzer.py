import email
import re
from collections import Counter
from urllib.parse import urlparse

SUSPICIOUS_DOMAINS = {
    "bit.ly", "tinyurl.com", "t.co", "goo.gl", "ow.ly", "adf.ly", "buff.ly"
}

URGENCY_KEYWORDS = {
    "urgent", "immediately", "action required", "verify", "confirm", "suspend",
    "deadline", "important", "security alert", "account locked", "reset password"
}

CREDENTIAL_PHRASES = {
    "login to your account", "verify your identity", "update your password",
    "confirm your account", "provide your credentials", "security verification"
}

HEADER_RISK_KEYS = {
    "x-mailer", "received", "from", "reply-to"
}

URL_REGEX = re.compile(r"https?://[\w\-\.\d/\?=&%]+", re.IGNORECASE)
IP_URL_REGEX = re.compile(r"https?://(?:\d{1,3}\.){3}\d{1,3}(?:[:/\s]|$)")


def parse_email(raw_content: str) -> dict:
    msg = email.message_from_string(raw_content)
    body = []
    for part in msg.walk():
        if part.get_content_type() == "text/plain":
            try:
                body.append(part.get_payload(decode=True).decode(part.get_content_charset("utf-8"), errors="replace"))
            except Exception:
                body.append(part.get_payload(decode=True, errors="replace") or "")
    if not body:
        payload = msg.get_payload(decode=True)
        if isinstance(payload, bytes):
            body.append(payload.decode("utf-8", errors="replace"))
    return {
        "subject": msg.get("subject", ""),
        "from": msg.get("from", ""),
        "headers": dict(msg.items()),
        "body": "\n".join(body) if body else ""
    }


def extract_urls(text: str) -> list[str]:
    return URL_REGEX.findall(text)


def analyze_text(text: str) -> dict:
    urls = extract_urls(text)
    shortener_urls = [u for u in urls if is_url_shortener(u)]
    suspicious_urls = [u for u in urls if is_suspicious_url(u) or is_url_shortener(u)]
    ip_urls = [u for u in urls if IP_URL_REGEX.search(u)]
    urgency_matches = [kw for kw in URGENCY_KEYWORDS if kw in text.lower()]
    credential_matches = [phrase for phrase in CREDENTIAL_PHRASES if phrase in text.lower()]
    spelling_warnings = count_spelling_issues(text)
    grammar_warnings = count_grammar_issues(text)
    reasons = []
    if suspicious_urls:
        reasons.append(f"Suspicious URLs detected: {len(suspicious_urls)}")
    if ip_urls:
        reasons.append("IP-address-based URL detected")
    if shortener_urls:
        reasons.append("URL shortener detected")
    if urgency_matches:
        reasons.append("Urgency language detected")
    if credential_matches:
        reasons.append("Credential harvesting language detected")
    if spelling_warnings > 2:
        reasons.append(f"{spelling_warnings} spelling issues found")
    if grammar_warnings > 1:
        reasons.append(f"{grammar_warnings} grammar issues found")
    return {
        "urls": urls,
        "suspicious_urls": suspicious_urls,
        "ip_urls": ip_urls,
        "shortener_urls": shortener_urls,
        "urgency_matches": urgency_matches,
        "credential_matches": credential_matches,
        "spelling_warnings": spelling_warnings,
        "grammar_warnings": grammar_warnings,
        "reasons": reasons,
    }


def is_suspicious_url(url: str) -> bool:
    parsed = urlparse(url)
    hostname = parsed.hostname or ""
    if hostname.count("-") and hostname.endswith(".com") and len(hostname.split(".")) > 2:
        return True
    if any(token in hostname for token in ("secure", "login", "verify", "account", "update")):
        return True
    return False


def is_url_shortener(url: str) -> bool:
    parsed = urlparse(url)
    domain = parsed.hostname or ""
    return domain.lower() in SUSPICIOUS_DOMAINS


def count_spelling_issues(text: str) -> int:
    words = re.findall(r"\b[a-zA-Z]{4,}\b", text)
    issues = sum(1 for word in words if word.lower() in {"recieve", "teh", "securty", "acct", "verfication", "passwrod"})
    return issues


def count_grammar_issues(text: str) -> int:
    sentences = re.split(r"[\.\!?]\s*", text)
    issues = 0
    for sentence in sentences:
        if sentence and sentence[0].islower():
            issues += 1
        if sentence.count(" ") > 0 and sentence.endswith(".") and sentence.count(",") > 3:
            issues += 1
    return issues


def summarize_analysis(raw_email: str) -> dict:
    parsed = parse_email(raw_email)
    headers = parsed["headers"]
    body = parsed["body"]
    header_scores = [k for k in HEADER_RISK_KEYS if k in {h.lower() for h in headers}]
    header_reasons = []
    if header_scores:
        header_reasons.append(f"Risky header fields found: {', '.join(header_scores)}")
    content_analysis = analyze_text(parsed["subject"] + "\n" + body)
    return {
        "subject": parsed["subject"],
        "sender": parsed["from"],
        "body": body,
        "headers": headers,
        "header_reasons": header_reasons,
        **content_analysis
    }

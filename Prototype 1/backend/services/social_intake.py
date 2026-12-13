"""Social mention intake helpers for CivicGram Stage 2."""

from __future__ import annotations

import hashlib
import hmac
import base64
import re
from typing import Any, Optional


_ISSUE_RE = re.compile(r"\b(?:issue|problem)\s*[:=]\s*(.*?)(?=\s*(?:[|;\n]|\blocation\s*[:=])|$)", re.IGNORECASE | re.DOTALL)
_LOCATION_RE = re.compile(r"\blocation\s*[:=]\s*(.*?)(?=\s*(?:[|;\n]|\b(?:issue|problem)\s*[:=])|$)", re.IGNORECASE | re.DOTALL)
_COORDINATES_RE = re.compile(r"^\s*(-?\d{1,2}(?:\.\d+)?)\s*,\s*(-?\d{1,3}(?:\.\d+)?)\s*$")
_SUBSCRIBE_RE = re.compile(r"^\s*(?:@civicgram\s+)?subscribe\s+(#?CL-\d{3,8})\s*$", re.IGNORECASE)
_UNSUBSCRIBE_RE = re.compile(r"^\s*(?:@civicgram\s+)?(?:stop|unsubscribe)\s+(#?CL-\d{3,8})\s*$", re.IGNORECASE)
_CLAIM_RE = re.compile(r"^\s*(?:@civicgram\s+)?claim\s+(#?CL-\d{3,8})\s*$", re.IGNORECASE)


def event_key(platform: str, provider_event_id: str) -> str:
    """Return a stable opaque event key suitable for an idempotency column."""
    raw = f"{platform.strip().lower()}:{provider_event_id.strip()}".encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def verify_meta_signature(body: bytes, signature: Optional[str], app_secret: str) -> bool:
    """Validate Meta's X-Hub-Signature-256 request signature."""
    if not app_secret or not signature or not signature.startswith("sha256="):
        return False
    expected = "sha256=" + hmac.new(app_secret.encode("utf-8"), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature)


def x_crc_response_token(crc_token: str, consumer_secret: str) -> str:
    """Create the HMAC response X requires for webhook CRC validation."""
    digest = hmac.new(consumer_secret.encode("utf-8"), crc_token.encode("utf-8"), hashlib.sha256).digest()
    return "sha256=" + base64.b64encode(digest).decode("ascii")


def verify_x_webhook_signature(body: bytes, signature: Optional[str], consumer_secret: str) -> bool:
    if not signature or not consumer_secret:
        return False
    digest = hmac.new(consumer_secret.encode("utf-8"), body, hashlib.sha256).digest()
    expected = "sha256=" + base64.b64encode(digest).decode("ascii")
    return hmac.compare_digest(expected, signature)


def parse_report_command(text: str) -> Optional[dict[str, Any]]:
    """Parse the strict public intake syntax: issue: ... | location: ... ."""
    issue_match = _ISSUE_RE.search(text or "")
    location_match = _LOCATION_RE.search(text or "")
    if not issue_match or not location_match:
        return None
    issue = re.sub(r"\s+", " ", issue_match.group(1)).strip(" |;\n\t")
    location = re.sub(r"\s+", " ", location_match.group(1)).strip(" |;\n\t")
    if len(issue) < 8 or len(location) < 3:
        return None
    coordinates = _COORDINATES_RE.match(location)
    lat = float(coordinates.group(1)) if coordinates else None
    lon = float(coordinates.group(2)) if coordinates else None
    if coordinates and (not -90 <= lat <= 90 or not -180 <= lon <= 180):
        return None
    return {"issue": issue[:1800], "location": location[:300], "lat": lat, "lon": lon}


def parse_subscription_command(text: str) -> tuple[str, Optional[str]]:
    """Return (action, issue-code) for explicit subscription commands."""
    match = _SUBSCRIBE_RE.match(text or "")
    if match:
        return "subscribe", match.group(1).upper().replace("CL-", "#CL-")
    match = _UNSUBSCRIBE_RE.match(text or "")
    if match:
        return "unsubscribe", match.group(1).upper().replace("CL-", "#CL-")
    return "", None


def parse_claim_command(text: str) -> Optional[str]:
    match = _CLAIM_RE.match(text or "")
    return match.group(1).upper().replace("CL-", "#CL-") if match else None


def instagram_mention_events(payload: dict[str, Any]) -> list[dict[str, Any]]:
    """Extract stable comment references from Meta's Instagram webhook envelope."""
    events: list[dict[str, Any]] = []
    for entry in payload.get("entry", []) if isinstance(payload.get("entry"), list) else []:
        account_id = str(entry.get("id") or "")
        for change in entry.get("changes", []) if isinstance(entry.get("changes"), list) else []:
            if change.get("field") != "mentions" or not isinstance(change.get("value"), dict):
                continue
            value = change["value"]
            if value.get("comment_id"):
                events.append({
                    "event_id": f"mention:{value['comment_id']}",
                    "account_id": account_id,
                    "comment_id": str(value["comment_id"]),
                    "media_id": str(value.get("media_id") or ""),
                    "event_type": "mention",
                })
        for item in entry.get("messaging", []) if isinstance(entry.get("messaging"), list) else []:
            message = item.get("message") if isinstance(item.get("message"), dict) else {}
            sender = item.get("sender") if isinstance(item.get("sender"), dict) else {}
            message_text = str(message.get("text") or "").strip()
            if sender.get("id") and message_text:
                events.append({
                    "event_id": f"dm:{message.get('mid') or item.get('timestamp') or message_text}",
                    "external_user_id": str(sender["id"]),
                    "external_handle": str(sender.get("username") or ""),
                    "text": message_text,
                    "event_type": "message",
                })
    return events


def x_mentions_events(payload: dict[str, Any]) -> list[dict[str, Any]]:
    """Normalize X API v2 mentions response into the internal event format."""
    users = {
        str(user.get("id")): user
        for user in payload.get("includes", {}).get("users", [])
        if isinstance(user, dict) and user.get("id")
    }
    events: list[dict[str, Any]] = []
    for post in payload.get("data", []) if isinstance(payload.get("data"), list) else []:
        if not isinstance(post, dict) or not post.get("id") or not post.get("author_id"):
            continue
        user = users.get(str(post["author_id"]), {})
        username = str(user.get("username") or "")
        events.append({
            "event_id": f"post:{post['id']}",
            "external_user_id": str(post["author_id"]),
            "external_handle": username,
            "text": str(post.get("text") or ""),
            "source_url": f"https://x.com/{username}/status/{post['id']}" if username else f"https://x.com/i/status/{post['id']}",
            "reply_to_id": str(post["id"]),
            "event_type": "mention",
        })
    return events


def x_direct_message_events(payload: dict[str, Any], own_user_id: str = "") -> list[dict[str, Any]]:
    """Normalize X Account Activity direct-message events for explicit commands."""
    users = {
        str(user.get("id_str") or user.get("id")): user
        for user in payload.get("users", {}).values()
        if isinstance(user, dict) and (user.get("id_str") or user.get("id"))
    } if isinstance(payload.get("users"), dict) else {}
    events: list[dict[str, Any]] = []
    for item in payload.get("direct_message_events", []) if isinstance(payload.get("direct_message_events"), list) else []:
        if not isinstance(item, dict) or item.get("type") != "message_create":
            continue
        message = item.get("message_create") if isinstance(item.get("message_create"), dict) else {}
        sender_id = str(message.get("sender_id") or "")
        message_data = message.get("message_data") if isinstance(message.get("message_data"), dict) else {}
        text = str(message_data.get("text") or "").strip()
        if not sender_id or sender_id == str(own_user_id) or not text:
            continue
        user = users.get(sender_id, {})
        events.append({
            "event_id": f"dm:{item.get('id') or message.get('message_id') or sender_id + ':' + text}",
            "external_user_id": sender_id,
            "external_handle": str(user.get("screen_name") or user.get("username") or ""),
            "text": text,
            "event_type": "message",
        })
    return events

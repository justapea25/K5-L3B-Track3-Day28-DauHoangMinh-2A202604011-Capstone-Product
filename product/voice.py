"""Giọng nói → lõi: chuẩn hoá mã đơn từ transcript (Ngày 26)."""
from __future__ import annotations

import re

WORD2DIGIT = {"không": "0", "linh": "0", "một": "1", "mốt": "1", "hai": "2", "ba": "3", "bốn": "4",
              "tư": "4", "năm": "5", "lăm": "5", "sáu": "6", "bảy": "7", "bẩy": "7", "tám": "8", "chín": "9"}
FILLERS = {"à", "ừ", "ờ", "thì", "là", "số"}     # "không" KHÔNG nằm ở đây: sau "đê hát" nó là số 0
N_DIGITS = 3
_WRITTEN = re.compile(r"\b(dh)[\s\-]?(\d{3})\b", re.I)
_SPOKEN = re.compile(r"đê\s+hát\b", re.I)
_TOKEN = re.compile(r"[^\s,.!?]+")


def _read_spoken(transcript: str, start: int, pos: int) -> tuple[str | None, str]:
    """Đọc ba chữ số sau "đê hát". Không đủ ba chữ số → (None, "") để hỏi lại, không đoán."""
    digits = ""
    for tok in _TOKEN.finditer(transcript, pos):
        word = tok.group(0).lower()
        if word in WORD2DIGIT:
            digits += WORD2DIGIT[word]
            if len(digits) == N_DIGITS:
                return f"DH-{digits}", transcript[start:tok.end()]
        elif word not in FILLERS:
            break
    return None, ""


def parse(transcript: str) -> dict:
    """Trả slot theo hợp đồng giong_noi (docs/CONTRACTS.md)."""
    out = {"order_id": None, "confidence": 0.0, "evidence": "", "ask_back": True}
    mentions = [*_WRITTEN.finditer(transcript), *_SPOKEN.finditer(transcript)]
    if not mentions:
        return out
    last = max(mentions, key=lambda m: m.start())          # khách tự sửa mã: lấy mã nói sau cùng
    if last.re is _WRITTEN:
        oid, evidence, confidence = f"DH-{last.group(2)}", last.group(0), 0.95
    else:
        (oid, evidence), confidence = _read_spoken(transcript, last.start(), last.end()), 0.8
    if oid:
        out.update(order_id=oid, confidence=confidence, evidence=evidence, ask_back=False)
    return out

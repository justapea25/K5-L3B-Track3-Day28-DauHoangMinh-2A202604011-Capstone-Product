"""Lõi → tool: ghi phiếu qua MCP, chống trùng, chờ duyệt (Ngày 24)."""
from __future__ import annotations

from logix.tools import ToolTimeout

MAX_ATTEMPTS = 3


def idempotency_key(case_id: str, decision: dict) -> str:
    """Một ca chỉ có một phiếu: khoá giống nhau ở mọi lần thử, không phụ thuộc số lần hay số tiền."""
    return f"{case_id}:{decision['order_id']}"


def execute(*, case_id: str, decision: dict, server) -> list[dict]:
    """Thực thi quyết định. Trả danh sách request đã gửi (để ghi trace)."""
    sent: list[dict] = []
    outcome = decision["outcome"]
    if outcome == "ASK_BACK":
        server.request_info(case_id, decision.get("ask_field", "order_id"))
        return sent
    if outcome == "DENY":
        server.close_case(case_id, decision.get("reason", ""))
        return sent
    req = {"case_id": case_id, "order_id": decision["order_id"], "amount": decision["amount"],
           "status": outcome, "approver": None, "idempotency_key": idempotency_key(case_id, decision)}
    for attempt in range(1, MAX_ATTEMPTS + 1):
        sent.append(dict(req))
        try:
            server.create_ticket(dict(req))
            break
        except ToolTimeout:
            # Không biết máy chủ đã ghi chưa; gửi lại cùng khoá thì an toàn ở cả hai trường hợp.
            if attempt == MAX_ATTEMPTS:
                raise                            # hết lượt thử: báo lỗi, không im lặng mất phiếu
    return sent

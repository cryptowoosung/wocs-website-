"""이모티콘 생성기 2종(일반·낙서풍)이 함께 쓰는 작은 규칙."""

RECENT_NAME_WINDOW = 20
MAX_NAME_ATTEMPTS = 5


def result_title(success: int, fail: int) -> str:
    """성공률에 따른 알림 제목. 성공 0장은 절대 '완료'로 보이면 안 된다."""
    if success == 0:
        return "🚨 이모티콘 전부 실패"
    if fail > 0:
        return "⚠️ 이모티콘 일부 실패"
    return "이모티콘 생성 완료"


def plan_with_unique_name(plan, previous: list) -> dict:
    """plan(previous) 를 최근 이름과 겹치지 않을 때까지 다시 부른다."""
    recent = {str(c.get("name", "")).strip() for c in previous[-RECENT_NAME_WINDOW:]}
    for attempt in range(1, MAX_NAME_ATTEMPTS + 1):
        data = plan(previous)
        name = str(data["character_name"]).strip()
        if name not in recent:
            return data
        print(f"[Step 2] 이름 '{name}' 은 최근 {RECENT_NAME_WINDOW}개와 겹침 → 다시 기획 ({attempt}/{MAX_NAME_ATTEMPTS})")
    raise RuntimeError(f"캐릭터 이름이 {MAX_NAME_ATTEMPTS}회 연속 최근 이름과 겹침")

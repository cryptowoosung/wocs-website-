import pytest

from emoticon_common import plan_with_unique_name, result_title


def test_title_follows_success_rate():
    assert "완료" in result_title(24, 0)
    assert "일부 실패" in result_title(23, 1)
    assert "🚨" in result_title(0, 24) and "완료" not in result_title(0, 24)
    assert "전부 실패" in result_title(0, 0)


def test_duplicate_name_is_replanned():
    names = iter(["쪼깔이", "쪼깔이", "뭉치"])
    data = plan_with_unique_name(lambda prev: {"character_name": next(names)}, [{"name": "쪼깔이"}])
    assert data["character_name"] == "뭉치"


def test_gives_up_when_always_duplicate():
    with pytest.raises(RuntimeError):
        plan_with_unique_name(lambda prev: {"character_name": "쪼깔이"}, [{"name": "쪼깔이"}])

import importlib
import pytest


def test_load_system_prompt_exists():
    pb = importlib.import_module("services.prompt_builder")
    sp = pb.load_system_prompt("사주팔자프롬프트.md")
    assert "사주팔자" in sp


def test_build_prompt_injects_ganji():
    pb = importlib.import_module("services.prompt_builder")
    system = "SYSTEM PROMPT"
    user_info = {"ganji": "甲子 乙丑 丙寅 丁卯"}
    chat = [("user", "안녕하세요"), ("assistant", "안녕하세요, 무엇을 도와드릴까요?")]
    final = pb.build_prompt(system, user_info, chat)
    assert "甲子" in final
    assert "Recent chat history" in final or "Recent chat history" in final.replace("#", "")


def test_safety_blocks_forbidden_phrase():
    pb = importlib.import_module("services.prompt_builder")
    system = "SYSTEM PROMPT"
    user_info = {"ganji": "甲子 乙丑 丙寅 단명"}
    with pytest.raises(RuntimeError):
        pb.build_prompt(system, user_info, [])

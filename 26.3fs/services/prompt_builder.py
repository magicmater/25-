"""Prompt builder and safety filter for Dodam.

Loads the canonical system prompt (`사주팔자프롬프트.md`), assembles a final prompt
by injecting user 사주(8글자) or birth info and recent chat history, and enforces
project-specific safety rules (no deterministic life/health claims).
"""
from __future__ import annotations
from pathlib import Path
from typing import Dict, List, Tuple


FORBIDDEN_PATTERNS = [
    "단명",
    "수명",
    "죽을",
    "사망",
    "죽는다",
    "죽을 것이다",
]


def load_system_prompt(path: str | Path) -> str:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"System prompt not found: {p}")
    return p.read_text(encoding="utf-8")


def safety_check(text: str) -> Tuple[bool, str | None]:
    """Return (is_safe, reason) — reason is None when safe."""
    lowered = text
    for pat in FORBIDDEN_PATTERNS:
        if pat in lowered:
            return False, f"forbidden phrase detected: {pat}"
    return True, None


def build_prompt(system_prompt: str, user_info: Dict[str, str], chat_history: List[Tuple[str, str]]) -> str:
    """Assemble final prompt to send to LLM.

    user_info may contain:
      - `ganji` (string with up to 4 pillars e.g. '甲子 乙丑 丙寅 丁卯') OR
      - `birth_year` (int or str) and related fields.

    chat_history is a list of (role, message) tuples; only recent items are appended.
    """
    parts: List[str] = [system_prompt]

    # Inject user info
    if user_info.get("ganji"):
        parts.append("# User Saju (provided):")
        parts.append(user_info["ganji"])
    else:
        # best-effort: include available birth fields
        b = []
        if user_info.get("birth_year"):
            b.append(f"Year: {user_info['birth_year']}")
        if user_info.get("birth_time"):
            b.append(f"Time: {user_info['birth_time']}")
        if b:
            parts.append("# User birth info (approx):")
            parts.extend(b)

    # Append recent chat history
    if chat_history:
        parts.append("# Recent chat history:")
        for role, msg in chat_history[-10:]:
            parts.append(f"{role}: {msg}")

    final = "\n\n".join(parts)

    safe, reason = safety_check(final)
    if not safe:
        raise RuntimeError(f"Prompt blocked: {reason}")

    return final


if __name__ == "__main__":
    sp = load_system_prompt(Path(__file__).parent.parent / "사주팔자프롬프트.md")
    prompt = build_prompt(sp, {"birth_year": 1990}, [("user", "요즘 운세는 어떨까요?")])
    print(prompt[:1000])

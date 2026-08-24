import traceback

from nonebot.matcher import Matcher
from pydantic import BaseModel


class ExceptionRecord(BaseModel):
    source: str
    """匹配器定义位置, 形如 ``File '...', line 12``"""
    matcher: str
    exception: str
    traceback: str


_cache: dict[str, dict[str, ExceptionRecord]] = {}


def _source_of(matcher: Matcher) -> str:
    source = matcher._source  # noqa: SLF001
    if source is None:
        return "<unknown>"
    return f"File {str(source.file)!r}, line {source.lineno}"


def add(message_id: str, matcher: Matcher, exc: Exception) -> None:
    record = ExceptionRecord(
        source=_source_of(matcher),
        matcher=repr(matcher),
        exception=repr(exc),
        traceback="".join(traceback.format_exception(exc)),
    )
    cached = _cache.get(message_id, {})
    cached[record.source] = record
    _cache[message_id] = cached


def get(message_id: str) -> list[ExceptionRecord]:
    cached = _cache.get(message_id)
    return list(cached.values()) if cached else []


def exists(message_id: str) -> bool:
    return message_id in _cache

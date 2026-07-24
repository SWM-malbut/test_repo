"""간단한 산술 유틸리티. AI 리뷰와 CI 동작 검증용."""


def add(a: int, b: int) -> int:
    """두 정수를 더한다."""
    return a + b


def divide(a: int, b: int) -> float:
    """a 를 b 로 나눈다. b 가 0 이면 ValueError 를 던진다."""
    if b == 0:
        raise ValueError("0 으로 나눌 수 없다")
    return a / b

# test_repo

형상 관리 파이프라인 검증용 저장소. Jira 연동과 PR 리뷰 자동화를 실제 프로젝트에 적용하기 전에 이곳에서 검증한다.

## Jira 연동

Jira 프로젝트 키: `SWM25`

브랜치, 커밋, PR 제목에 이슈 키가 포함되어야 Jira 개발 패널에 자동으로 연결된다. 키가 없으면 CI에서 실패한다.

## 명명 규칙

| 항목 | 형식 | 예시 |
|---|---|---|
| 브랜치 | `<type>/SWM25-<번호>-<설명>` | `feature/SWM25-12-health-check` |
| 커밋 | `<type>(SWM25-<번호>): <설명>` | `feat(SWM25-12): add health check endpoint` |
| PR 제목 | 커밋과 동일 형식 | `feat(SWM25-12): add health check endpoint` |

PR 제목은 대괄호 형식 `[SWM25-<번호>] <설명>` 도 허용한다. 커밋이 하나인 PR은 GitHub 이 커밋 메시지를 제목으로 자동 채우므로, 그대로 두면 통과한다.

브랜치와 PR 제목은 **같은 이슈 번호**를 가리켜야 한다. 다르면 CI 에서 실패한다.

`<type>` 은 다음 중 하나를 사용한다.

`feat`, `fix`, `refactor`, `docs`, `test`, `chore`, `perf`, `ci`

## 브랜치 전략

- `main` 은 항상 배포 가능한 상태를 유지한다
- `main` 에 직접 push 하지 않는다. 모든 변경은 PR을 거친다
- 작업 브랜치는 `main` 에서 분기하고, 머지 후 삭제한다

## PR 규칙

- PR 하나는 이슈 하나에 대응한다
- 승인 1인 이상, CI 전체 통과 후에만 머지 가능하다
- 새 커밋이 push 되면 기존 승인은 무효화된다

## 로컬 검증

PR을 올리기 전에 로컬에서 먼저 확인한다.

```bash
ruff check .
ruff format --check .
pytest --cov
```

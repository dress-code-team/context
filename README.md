# 드레스코드 팀 명세

드레스 투어를 준비하고 피팅 경험을 기록하는 사용자를 위한 웨딩 투어 취향 분석 서비스의 개발 기준이다. 초기 기획서와 팀 Notion을 바탕으로 작성했다.

| 작업 중 궁금한 점 | 확인할 문서 |
| --- | --- |
| 첫 방문 전부터 다음 샵 방문까지 어떤 경험을 제공하는가? | [MVP와 수용 조건](product/mvp.md) |
| 후보·방문·피팅·디자인은 어떻게 다른가? | [도메인 용어](domain/glossary.md) |
| 이미지 열람, 피드백 삭제, 추가 추천에 어떤 조건이 붙는가? | [도메인 규칙](domain/rules.md) |
| 기획한 API의 메서드와 경로는 무엇인가? | [OpenAPI 초기 목록](api/openapi.yaml) · [팀 Notion 상세 명세](https://marshy-english-c17.notion.site/API-43244d828e6780678d2ef48de4341996) |
| 구현된 API를 프론트에서 어떻게 확인하는가? | [첫 연동 가이드](api/first-integration.md) |
| 백엔드에서 API와 업무 로직은 어디에 두는가? | [도메인별 패키지와 계층](domain/backend-architecture.md) |
| 기획서와 API 표 사이에서 아직 결정할 내용은 무엇인가? | [결정 대기 목록](decisions/open-questions.md) |
| API 변경 PR을 어떻게 검토하는가? | [팀 API 리뷰 스킬](skills/review-api-change/SKILL.md) |
| 회의, 결정, 데일리 개발 회고는 어디에 남기는가? | [팀 위키](https://github.com/dress-code-team/context/wiki) · [날짜별 회고 작성](https://github.com/dress-code-team/context/actions/workflows/daily-retrospective.yml) |

## 팀 작업 방식

기능 이슈에는 사용자 상황과 수용 조건을 적는다. 프론트엔드와 백엔드는 공통 도메인 용어와 규칙을 기준으로 구현하고, PR에서 기대 동작을 테스트나 재현 결과와 대조한다. 칸반 보드에서 작업 상태를 공유한다.

데일리 개발 회고는 한국 시간 기준으로 날짜마다 위키 한 페이지에 모은다. 첫 작성자가 페이지를 만들고, 이후에는 같은 페이지에 각자의 기록을 덧붙인다. 회고에서 정한 개선은 후속 이슈로 연결한다. 제품 동작이나 API에 대한 합의가 바뀌면 결정 기록에 근거를 남기고 해당 명세와 수용 조건을 갱신한다. [회고 양식](https://github.com/dress-code-team/context/wiki/데일리-개발-회고-양식)

## 앱에 명세 변경 반영하기

1. 이 저장소의 작업 브랜치에서 명세를 수정하고 PR을 연다. API 변경은 Notion의 해당 기능과 영향을 받는 화면·서버 기능을 PR에 연결한다.
2. 명세가 병합되면 앱 작업 브랜치에서 `git -C context fetch origin main`과 `git -C context checkout --detach <명세-커밋-SHA>`를 실행한다.
3. 앱에서 `git add context`로 참조 변경을 커밋한다. 양쪽 계약이 바뀌면 백엔드와 프론트 PR에 같은 SHA를 기록한다.
4. 팀원은 앱을 업데이트한 뒤 `git submodule update --init --recursive`로 해당 버전을 받는다.

OpenAPI 목록은 2026-12-12 기획 변경을 반영한 27개 작업이다. 경로는 표에 적힌 상대 경로를 유지했다. 요청 DTO, 인증 전달 방식과 HTTP 상태 코드는 개별 상세 문서와 대조해 채운다. 앱에서 사용할 수 있는 기능은 해당 앱의 구현 및 테스트에서 확인한다.

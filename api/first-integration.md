# 첫 API 연동

기능의 목적과 수용 조건은 [팀 명세 인덱스](../README.md)와 Notion에서 확인한다. [기획 API 목록](openapi.yaml)은 논의한 메서드와 경로를 담는다. 프론트에서 호출할 필드명·타입은 연동 대상 백엔드에서 생성한 OpenAPI JSON을 기준으로 확인한다.

| 도구 또는 문서 | 언제, 어떻게 쓰는가 |
| --- | --- |
| springdoc-openapi | 백엔드가 실행될 때 Spring MVC 컨트롤러·DTO와 명시한 문서 애너테이션을 읽어 구현 명세를 생성한다. 업무 API를 추가하기 전에는 경로 목록이 비어 있다. |
| OpenAPI JSON | 로컬 백엔드의 `GET /v3/api-docs`에서 받는다. 프론트 개발자와 AI는 같은 서버에서 받은 파일을 열어 경로, 필수 필드, 스키마 참조와 응답 코드를 확인한다. |
| Swagger UI | 같은 서버의 `/swagger-ui.html`을 열고 작업을 선택해 예시 요청을 보낸다. 실제 응답의 상태 코드와 본문을 합의한 예시 및 JSON과 대조한다. |

## 공통 오류 응답

오류 본문은 `success: false`, `code`, `message`, `data: null`을 담는다. 프론트는 HTTP 상태와 본문의 코드를 함께 확인한다.

| 오류 상황 | HTTP | 본문의 `code` |
| --- | --- | --- |
| JSON을 읽을 수 없거나 필드 타입이 다름. 예를 들어 정수 ID에 `"11"` 또는 `11.9`, 문자열에 `true`, enum에 숫자를 보내면 형식 오류로 처리한다. | 400 | `COMMON400` |
| 요청한 경로가 존재하지 않음 | 404 | `COMMON404` |
| 해당 경로에서 지원하지 않는 HTTP 메서드 | 405 | `COMMON405` |
| 해당 작업이 지원하지 않는 요청 미디어 타입(`Content-Type`) | 415 | `COMMON415` |
| 서버에서 예상하지 못한 예외가 발생함 | 500 | `COMMON500` |

도메인 오류는 해당 상태와 코드를 유지한다. 존재하지 않는 태그 ID를 보내면 빌더는 HTTP 400 `DESIGN4001`, [피팅 작성](../domain/rules.md#피팅-기록-입력)은 HTTP 400 `TOUR4001`을 반환한다. 피팅에 참고 이미지를 연결할 수 없을 때는 HTTP 404 `DESIGN404`를 반환한다. [JSON 타입 검증](https://github.com/dress-code-team/backend/pull/14#issuecomment-7648013325) · [공통 오류 코드 통합](https://github.com/dress-code-team/backend/pull/29#issuecomment-7653879892)

## 한 기능을 연결할 때

업무 API는 해당 도메인의 `controller`에 구현한다. 요청을 처리하는 계층과 서비스·저장소의 책임은 [백엔드 패키지와 계층](../domain/backend-architecture.md)을 따른다.

1. 화면 담당자와 서버 담당자가 요청 하나, 성공 응답 하나, 화면에서 처리할 대표 오류 하나를 합의한다. 팀 문서에서 결정되지 않은 항목은 [결정 대기 목록](../decisions/open-questions.md)을 확인한다.
2. 백엔드 담당자가 앱 README에 따라 해당 리비전의 서버를 `local` 프로필로 실행한다. Swagger UI에서 호출해 보고 생성된 JSON에 합의한 필드·상태 코드가 표현되는지 확인한다. 빠진 내용은 컨트롤러, DTO 또는 문서 애너테이션에서 보완한다.
3. 프론트 담당자가 프론트 루트에서 `npm run api:pull`을 실행한다. 서버 주소가 다르면 `npm run api:pull -- http://localhost:8081/v3/api-docs`처럼 전체 주소를 전달한다. 개발자와 AI는 로컬 파일 `.api/openapi.json`에서 작업의 `requestBody`, `responses`와 연결된 `components.schemas`를 따라간다.
4. 리뷰에는 확인한 백엔드 리비전과 메서드·경로, 실제 응답 예시 또는 테스트 결과를 남긴다. JSON의 `info.version`은 서버 실행자가 지정한 리비전이다. `working-tree`이면 버전 미지정, `-dirty`이면 로컬 수정 포함이므로 다른 팀원이 재현할 때는 커밋한 버전에서 다시 실행해 받는다. 기획과 실제 응답이 다르면 두 출처를 함께 남겨 담당자와 확인한다.

## AI와 작업할 때

백엔드·프론트·공유 명세 저장소 루트마다 Codex용 `AGENTS.md`가 있다. Claude Code는 같은 위치의 `CLAUDE.md`에서 `@AGENTS.md`를 가져온다. 앱에서 작업하면 앱이 고정한 `context` 아래의 이 가이드와 [API 변경 리뷰 지침](../skills/review-api-change/SKILL.md)을 따른다.

예를 들어 프론트에서는 “방금 받은 `.api/openapi.json`의 백엔드 버전을 알려 주고, 이 화면이 보내는 필드와 처리하는 오류를 해당 작업의 스키마와 대조해 줘”라고 요청할 수 있다.

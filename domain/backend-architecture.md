# 백엔드 패키지와 계층

백엔드는 도메인별로 패키지를 나누고 각 도메인 안에 필요한 계층을 둔다. 업무 HTTP API의 진입점은 `team.dresscode.domain.<도메인>.controller`다. 예를 들어 드레스샵 API는 `team.dresscode.domain.shop.controller`에서 구현한다.

| 도메인 내부 패키지 | 책임 |
| --- | --- |
| `controller` | HTTP 메서드와 경로를 매핑하고, 요청 DTO를 검증한 뒤 서비스를 호출해 응답 DTO와 상태 코드를 반환한다. 요청·응답 DTO는 필요에 따라 `controller.dto`에 둔다. |
| `service` | 유스케이스를 수행하고 도메인 규칙과 트랜잭션 경계를 관리한다. |
| `repository` | 영속 데이터의 조회와 저장을 담당한다. |

예를 들어 드레스샵 조회 요청은 `shop.controller`에서 받고, `shop.service`가 조회를 수행하며, 데이터 접근은 `shop.repository`가 담당한다. 각 패키지는 해당 역할을 구현할 때 추가한다.

Spring Boot 시작 클래스는 `team.dresscode`, 공통 보안 설정은 `team.dresscode.config`에 둔다. springdoc은 `team.dresscode.domain` 하위의 MVC 핸들러를 탐색한다. 새 API를 추가하면 해당 도메인의 컨트롤러가 선언한 메서드·경로와 DTO가 생성된 JSON에 반영되는지 [첫 연동 절차](../api/first-integration.md)에 따라 확인한다.

## 공통 예외 처리와 디자인 소유자

인증과 업무 도메인은 `team.dresscode.common.response`의 예외 타입과 처리기를 공유한다. 인증 오류 코드도 같은 체계에 추가한다. 통합 시 디자인·피팅의 기존 오류와 인증 오류가 각각 약속한 HTTP 상태와 본문 코드를 반환하는지 함께 검증한다. [공통 오류 응답](../api/first-integration.md#공통-오류-응답) · [인증 통합 합의](https://github.com/dress-code-team/backend/pull/29#discussion_r4898862856)

`POST /designs`의 소유자는 검증된 액세스 토큰의 `sub`에 담긴 회원 ID다. 인증 통합 시 `CurrentUserProvider`가 이 ID를 제공하도록 연결한다. 서로 다른 두 회원이 각자 디자인을 저장했을 때 각 행의 `dress_designs.user_id`가 요청한 회원 ID와 일치해야 한다. [소유자 검증 합의](https://github.com/dress-code-team/backend/pull/29#discussion_r4898899179) · [실제 컬럼명 확인](https://github.com/dress-code-team/backend/pull/29#issuecomment-7653879892)

## 이미지 생성 작업과 API 서버 운영

운영 DB에 연결하는 API 서버는 한 번에 한 인스턴스만 실행한다. 배포할 때도 기존 API 프로세스가 종료된 뒤 새 프로세스를 시작한다. [운영 배포 구성](https://github.com/dress-code-team/backend/pull/32) · [이미지 생성 작업 논의](https://github.com/dress-code-team/backend/pull/33#issuecomment-7670027870)

서버가 시작되면 `ImageGenerationWorker`는 이전 실행에서 끝나지 않은 `PENDING`·`RUNNING` 작업을 `FAILED`로 바꾸고 오류 코드 `INTERRUPTED`를 기록한다. 화면은 상태 조회에서 이 코드를 받으면 대기를 끝내고 바로 ‘다시 만들기’를 제공한다. 사용자가 다시 만들기를 선택하면 [이미지 생성 규칙](rules.md)에 따라 새 `requestKey`로 요청한다.

## 패키지 설명과 검증

`shop.controller/package-info.java`는 드레스샵 컨트롤러 패키지의 용도를 설명하는 선택적 Javadoc 파일이다. Spring MVC와 springdoc은 실제 컨트롤러의 요청 매핑을 사용하므로 이 파일 없이도 동작한다. 새 도메인에서는 첫 컨트롤러를 구현할 때 패키지를 만들면 된다.

| 백엔드 테스트 | 검증 범위 |
| --- | --- |
| `team.dresscode.BootstrapTest` | 서버를 임의 포트에서 실행한다. MySQL에서 Flyway V1 성공 이력과 `dress_shop`의 `id`, `name` 열을 조회하고, 인증 없이 `GET /actuator/health`를 호출해 HTTP 200과 `UP`을 확인한다. |
| `ControllerDiscoveryTest` | 드레스샵 패키지의 테스트용 컨트롤러에 요청을 보내 HTTP 200을 확인하고, 같은 GET 작업이 `/v3/api-docs`에 포함되는지 검증한다. |

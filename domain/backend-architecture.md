# 백엔드 패키지와 계층

백엔드는 도메인별로 패키지를 나누고 각 도메인 안에 필요한 계층을 둔다. 업무 HTTP API의 진입점은 `team.dresscode.domain.<도메인>.controller`다. 예를 들어 드레스샵 API는 `team.dresscode.domain.shop.controller`에서 구현한다.

| 도메인 내부 패키지 | 책임 |
| --- | --- |
| `controller` | HTTP 메서드와 경로를 매핑하고, 요청 DTO를 검증한 뒤 서비스를 호출해 응답 DTO와 상태 코드를 반환한다. 요청·응답 DTO는 필요에 따라 `controller.dto`에 둔다. |
| `service` | 유스케이스를 수행하고 도메인 규칙과 트랜잭션 경계를 관리한다. |
| `repository` | 영속 데이터의 조회와 저장을 담당한다. |

예를 들어 드레스샵 조회 요청은 `shop.controller`에서 받고, `shop.service`가 조회를 수행하며, 데이터 접근은 `shop.repository`가 담당한다. 각 패키지는 해당 역할을 구현할 때 추가한다.

Spring Boot 시작 클래스는 `team.dresscode`, 공통 보안 설정은 `team.dresscode.config`에 둔다. springdoc은 `team.dresscode.domain` 하위의 MVC 핸들러를 탐색한다. 새 API를 추가하면 해당 도메인의 컨트롤러가 선언한 메서드·경로와 DTO가 생성된 JSON에 반영되는지 [첫 연동 절차](../api/first-integration.md)에 따라 확인한다.

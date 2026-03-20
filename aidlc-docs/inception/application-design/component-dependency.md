# 컴포넌트 의존 관계

## 의존 관계 매트릭스

| 컴포넌트 | 의존 대상 | 관계 유형 |
|----------|-----------|-----------|
| auth | store (매장 활성 확인) | 데이터 조회 |
| store | auth (관리자 계정 생성) | 데이터 생성 |
| menu | auth (권한 확인) | 인증 |
| order | auth (권한 확인), table (세션 확인), menu (가격 검증), sse (알림) | 복합 |
| table | auth (권한 확인), order (이력 보관), cart (장바구니 정리), sse (알림) | 복합 |
| cart | auth (권한 확인), table (그룹 확인), menu (메뉴 검증), sse (동기화) | 복합 |
| sse | auth (토큰 검증) | 인증 |

## 데이터 흐름도

```
+------------------+
|   SuperAdmin UI  |
|  /super-admin/*  |
+--------+---------+
         |
         v
+--------+---------+     +------------------+
|   store 서비스   |---->|   auth 서비스    |
+------------------+     +--------+---------+
                                  |
                    +-------------+-------------+
                    |             |             |
                    v             v             v
             +-----------+ +-----------+ +-----------+
             | Admin UI  | |Customer UI| | Table UI  |
             | /admin/*  | |/customer/*| | (태블릿)  |
             +-----+-----+ +-----+-----+ +-----------+
                   |             |
         +---------+------+------+---------+
         |         |      |      |         |
         v         v      v      v         v
    +---------+ +------+ +----+ +-----+ +-----+
    |  menu   | |order | |cart| |table| | sse |
    | 서비스  | |서비스| |서비스| |서비스| |서비스|
    +---------+ +--+---+ +-+--+ +--+--+ +--+--+
                   |       |       |        ^
                   +-------+-------+--------+
                           |
                     SSE 이벤트 발행
```

## 통신 패턴

### 1. 동기 통신 (REST API)
- 모든 클라이언트 <-> 백엔드 통신은 REST API
- 요청 -> 서비스 로직 -> DB 조회/저장 -> 응답

### 2. 비동기 통신 (SSE)
- 서버 -> 클라이언트 단방향 이벤트 스트림
- 이벤트 발행 흐름:
  1. 서비스에서 데이터 변경 발생
  2. 해당 서비스가 SSEService의 broadcast 메서드 호출
  3. SSEService가 연결된 클라이언트에 이벤트 전송

### 3. 이벤트 발행 시나리오

| 트리거 | 발행 서비스 | 이벤트 타입 | 수신 대상 |
|--------|------------|------------|-----------|
| 주문 생성 | OrderService | `order:new` | 매장 관리자 |
| 주문 상태 변경 | OrderService | `order:status` | 매장 관리자 + 해당 테이블 |
| 주문 삭제 | OrderService | `order:deleted` | 매장 관리자 |
| 장바구니 변경 | CartService | `cart:updated` | 그룹 내 모든 테이블 |
| 주문 잠금/해제 | CartService | `cart:locked` | 그룹 내 모든 테이블 |
| 그룹 변경 | TableService | `group:changed` | 해당 그룹 테이블들 |
| 이용 완료 | TableService | `table:completed` | 매장 관리자 |

## 인증 흐름

```
슈퍼 관리자: 환경변수 계정 -> JWT (role: super_admin)
매장 관리자: store_id + username + password -> JWT (role: admin, store_id)
테이블 고객: store_id + table_number + password -> JWT (role: table, store_id, table_id, group_id?)
```

### JWT 토큰 페이로드
```
{
  "sub": "user_identifier",
  "role": "super_admin | admin | table",
  "store_id": "매장 식별자",
  "table_id": "테이블 ID (테이블용)",
  "group_id": "그룹 ID (테이블용, 선택)",
  "exp": "만료 시간 (16시간)"
}
```

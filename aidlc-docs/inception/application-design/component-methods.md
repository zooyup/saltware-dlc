# 컴포넌트 메서드 시그니처

## 백엔드 API 메서드

### 1. auth (인증)

| 메서드 | 경로 | 목적 | 입력 | 출력 |
|--------|------|------|------|------|
| POST | `/api/v1/auth/super-admin/login` | 슈퍼 관리자 로그인 | username, password | JWT 토큰 |
| POST | `/api/v1/auth/admin/login` | 매장 관리자 로그인 | store_id, username, password | JWT 토큰 |
| POST | `/api/v1/auth/admin/logout` | 매장 관리자 로그아웃 | JWT 토큰 (헤더) | 성공/실패 |
| POST | `/api/v1/auth/table/login` | 테이블 태블릿 인증 | store_id, table_number, password | JWT 토큰, 테이블 정보 |

### 2. store (매장 관리)

| 메서드 | 경로 | 목적 | 입력 | 출력 |
|--------|------|------|------|------|
| POST | `/api/v1/stores` | 매장 생성 | store_id, admin_username, admin_password | 생성된 매장 정보 |
| GET | `/api/v1/stores` | 매장 목록 조회 | - | 매장 목록 |
| PATCH | `/api/v1/stores/{store_id}/toggle` | 매장 활성/비활성 토글 | - | 변경된 상태 |
| DELETE | `/api/v1/stores/{store_id}` | 매장 삭제 | - | 성공/실패 |

### 3. menu (메뉴 관리)

| 메서드 | 경로 | 목적 | 입력 | 출력 |
|--------|------|------|------|------|
| GET | `/api/v1/menus/categories` | 카테고리 목록 조회 | store_id (JWT) | 카테고리 목록 |
| POST | `/api/v1/menus/categories` | 카테고리 생성 | name, display_order | 생성된 카테고리 |
| PUT | `/api/v1/menus/categories/{id}` | 카테고리 수정 | name, display_order | 수정된 카테고리 |
| DELETE | `/api/v1/menus/categories/{id}` | 카테고리 삭제 | - | 성공/실패 |
| GET | `/api/v1/menus/items` | 메뉴 항목 조회 | store_id (JWT), category_id (선택) | 메뉴 목록 |
| POST | `/api/v1/menus/items` | 메뉴 항목 생성 | name, price, description, category_id, image_url, display_order | 생성된 메뉴 |
| PUT | `/api/v1/menus/items/{id}` | 메뉴 항목 수정 | (위와 동일) | 수정된 메뉴 |
| DELETE | `/api/v1/menus/items/{id}` | 메뉴 항목 삭제 | - | 성공/실패 |
| PATCH | `/api/v1/menus/items/reorder` | 메뉴 순서 변경 | item_ids (순서대로) | 성공/실패 |

### 4. order (주문 관리)

| 메서드 | 경로 | 목적 | 입력 | 출력 |
|--------|------|------|------|------|
| POST | `/api/v1/orders` | 주문 생성 | table_id, items[{menu_item_id, quantity}] | 주문 번호, 주문 정보 |
| GET | `/api/v1/orders` | 현재 세션 주문 조회 | table_id (JWT), cursor, limit | 주문 목록 (무한 스크롤) |
| GET | `/api/v1/orders/admin` | 관리자용 주문 조회 | store_id (JWT), table_id (선택) | 테이블별 주문 목록 |
| PATCH | `/api/v1/orders/{id}/status` | 주문 상태 변경 | status (pending/preparing/completed) | 변경된 주문 |
| DELETE | `/api/v1/orders/{id}` | 주문 삭제 (관리자) | - | 성공/실패 |
| GET | `/api/v1/orders/history` | 과거 주문 이력 조회 | table_id, date_from, date_to | 주문 이력 목록 |

### 5. table (테이블 관리)

| 메서드 | 경로 | 목적 | 입력 | 출력 |
|--------|------|------|------|------|
| POST | `/api/v1/tables` | 테이블 생성/설정 | table_number, password | 테이블 정보 |
| GET | `/api/v1/tables` | 테이블 목록 조회 | store_id (JWT) | 테이블 목록 (주문액 포함) |
| POST | `/api/v1/tables/{id}/complete` | 테이블 이용 완료 | - | 성공/실패 |
| POST | `/api/v1/tables/groups` | 테이블 그룹 생성 | table_ids, master_table_id | 그룹 정보 |
| DELETE | `/api/v1/tables/groups/{group_id}` | 테이블 그룹 해제 | cart_action (clear/keep) | 성공/실패 |
| GET | `/api/v1/tables/groups` | 그룹 목록 조회 | store_id (JWT) | 그룹 목록 |

### 6. cart (장바구니)

| 메서드 | 경로 | 목적 | 입력 | 출력 |
|--------|------|------|------|------|
| GET | `/api/v1/cart` | 그룹 장바구니 조회 | table_id (JWT) | 장바구니 항목 목록 |
| POST | `/api/v1/cart/items` | 장바구니 항목 추가 | menu_item_id, quantity | 업데이트된 장바구니 |
| PATCH | `/api/v1/cart/items/{id}` | 장바구니 항목 수량 변경 | quantity | 업데이트된 장바구니 |
| DELETE | `/api/v1/cart/items/{id}` | 장바구니 항목 삭제 | - | 업데이트된 장바구니 |
| DELETE | `/api/v1/cart` | 장바구니 비우기 | - | 성공/실패 |
| POST | `/api/v1/cart/lock` | 주문 잠금 | - | 잠금 상태 |
| POST | `/api/v1/cart/unlock` | 주문 잠금 해제 | - | 잠금 상태 |

### 7. sse (실시간 이벤트)

| 메서드 | 경로 | 목적 | 입력 | 출력 |
|--------|------|------|------|------|
| GET | `/api/v1/sse/connect` | SSE 연결 | JWT 토큰 (쿼리 파라미터) | SSE 이벤트 스트림 |

**SSE 이벤트 타입:**
- `order:new` - 신규 주문 알림 (관리자용)
- `order:status` - 주문 상태 변경 (관리자/고객용)
- `order:deleted` - 주문 삭제 알림 (관리자용)
- `cart:updated` - 그룹 장바구니 변경 (고객용)
- `cart:locked` - 주문 잠금 상태 변경 (고객용)
- `group:changed` - 그룹 구성 변경 (고객용)
- `table:completed` - 테이블 이용 완료 (관리자용)

# 서비스 레이어 정의

## 서비스 개요

각 도메인 컴포넌트의 비즈니스 로직을 담당하는 서비스 레이어.
라우트(API 엔드포인트) -> 서비스(비즈니스 로직) -> 모델(DB 접근) 순서로 호출.

---

## 1. AuthService (인증 서비스)

### 책임
- 사용자 인증 및 JWT 토큰 관리

### 주요 메서드
- `authenticate_super_admin(username, password)` -> JWT 토큰
  - 환경변수에 저장된 고정 계정과 비교
- `authenticate_admin(store_id, username, password)` -> JWT 토큰
  - 매장 활성 상태 확인 -> bcrypt 비밀번호 검증 -> JWT 발급
- `authenticate_table(store_id, table_number, password)` -> JWT 토큰
  - 매장 활성 상태 확인 -> 테이블 비밀번호 검증 -> JWT 발급
- `verify_token(token)` -> 사용자 정보
  - JWT 토큰 검증 및 디코딩
- `check_login_attempts(identifier)` -> 허용/차단
  - 로그인 시도 횟수 확인 및 제한

### 오케스트레이션
- 로그인 시도 제한 체크 -> 인증 -> 토큰 발급 -> 시도 횟수 리셋

---

## 2. StoreService (매장 서비스)

### 책임
- 매장 CRUD 및 상태 관리

### 주요 메서드
- `create_store(store_id, admin_username, admin_password)` -> 매장 정보
  - 매장 생성 + 관리자 계정 동시 생성
- `list_stores()` -> 매장 목록
- `toggle_store_status(store_id)` -> 변경된 상태
- `delete_store(store_id)` -> 성공/실패
  - 관련 테이블, 메뉴, 주문 데이터 처리

---

## 3. MenuService (메뉴 서비스)

### 책임
- 메뉴 카테고리 및 항목 CRUD, 순서 관리

### 주요 메서드
- `list_categories(store_id)` -> 카테고리 목록 (순서 정렬)
- `create_category(store_id, name, display_order)` -> 카테고리
- `update_category(category_id, name, display_order)` -> 카테고리
- `delete_category(category_id)` -> 성공/실패
- `list_items(store_id, category_id?)` -> 메뉴 목록 (순서 정렬)
- `create_item(store_id, item_data)` -> 메뉴 항목
  - 필수 필드 검증, 가격 범위 검증
- `update_item(item_id, item_data)` -> 메뉴 항목
- `delete_item(item_id)` -> 성공/실패
- `reorder_items(item_ids)` -> 성공/실패

---

## 4. OrderService (주문 서비스)

### 책임
- 주문 생성, 상태 관리, 이력 관리

### 주요 메서드
- `create_order(table_id, items)` -> 주문 정보
  - 테이블 세션 확인 (없으면 새 세션 시작) -> 주문 생성 -> SSE 알림 발송
- `get_session_orders(table_id, cursor, limit)` -> 주문 목록 (무한 스크롤)
- `get_admin_orders(store_id, table_id?)` -> 테이블별 주문 목록
- `update_order_status(order_id, status)` -> 주문 정보
  - 상태 변경 -> SSE 알림 발송
- `delete_order(order_id)` -> 성공/실패
  - 주문 삭제 -> 테이블 총 주문액 재계산 -> SSE 알림 발송
- `get_order_history(table_id, date_from, date_to)` -> 이력 목록

### 오케스트레이션
- 주문 생성: 세션 확인 -> 메뉴 가격 검증 -> 주문 저장 -> SSE 이벤트 발행

---

## 5. TableService (테이블 서비스)

### 책임
- 테이블 설정, 세션 라이프사이클, 그룹 관리

### 주요 메서드
- `create_table(store_id, table_number, password)` -> 테이블 정보
- `list_tables(store_id)` -> 테이블 목록 (현재 주문액 포함)
- `complete_table_session(table_id)` -> 성공/실패
  - 현재 주문 -> OrderHistory로 보관 -> 테이블 리셋 -> SSE 알림
- `create_group(table_ids, master_table_id)` -> 그룹 정보
  - 테이블들에 group_id 할당 -> SSE 그룹 변경 알림
- `delete_group(group_id, cart_action)` -> 성공/실패
  - 잔여 장바구니 처리 -> group_id 해제 -> SSE 알림
- `list_groups(store_id)` -> 그룹 목록

### 오케스트레이션
- 이용 완료: 주문 보관 -> 장바구니 비우기 -> 세션 종료 -> 테이블 리셋 -> SSE 알림

---

## 6. CartService (장바구니 서비스)

### 책임
- 그룹 장바구니 중앙 관리, 주문 잠금

### 주요 메서드
- `get_cart(table_id)` -> 장바구니 항목 목록
  - 그룹 소속이면 그룹 전체 장바구니 반환
- `add_item(table_id, menu_item_id, quantity)` -> 업데이트된 장바구니
  - 항목 추가 -> SSE 장바구니 변경 이벤트 발행
- `update_item_quantity(cart_item_id, quantity)` -> 업데이트된 장바구니
  - 수량 변경 -> SSE 이벤트
- `remove_item(cart_item_id)` -> 업데이트된 장바구니
  - 항목 삭제 -> SSE 이벤트
- `clear_cart(table_id)` -> 성공/실패
- `lock_cart(table_id)` -> 잠금 상태
  - 주문 진행 중 다른 기기 잠금 -> SSE 잠금 이벤트
- `unlock_cart(table_id)` -> 잠금 상태

### 오케스트레이션
- 장바구니 변경: 그룹 확인 -> DB 업데이트 -> 그룹 내 모든 테이블에 SSE 브로드캐스트

---

## 7. SSEService (실시간 이벤트 서비스)

### 책임
- SSE 연결 관리, 이벤트 브로드캐스팅

### 주요 메서드
- `connect(user_type, user_id, store_id)` -> SSE 스트림
  - 연결 등록 (관리자: 매장별, 고객: 그룹별)
- `disconnect(connection_id)` -> void
- `broadcast_to_store(store_id, event_type, data)` -> void
  - 해당 매장의 관리자 연결에 이벤트 전송
- `broadcast_to_group(group_id, event_type, data)` -> void
  - 해당 그룹의 고객 연결에 이벤트 전송
- `broadcast_to_table(table_id, event_type, data)` -> void
  - 특정 테이블 연결에 이벤트 전송

### 연결 관리
- 인메모리 연결 풀: `{connection_id: {stream, user_type, store_id, table_id, group_id}}`
- 연결 끊김 감지 및 자동 정리
- 매장별/그룹별 연결 인덱싱으로 빠른 브로드캐스트

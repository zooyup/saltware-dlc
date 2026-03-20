# Unit 2 - 비즈니스 로직 모델

## 1. 매장 관리자 로그인 플로우

```
입력: store_code, username, password
  |
  v
로그인 시도 횟수 확인
  |-- 5회 이상 & 1분 미경과 -> 에러 429
  |
  v
store_code로 Store 조회
  |-- 없음 -> 에러 401 "사용자명 또는 비밀번호가 올바르지 않습니다"
  |-- is_active=False -> 에러 403 "비활성화된 매장입니다"
  |
  v
store_id + username으로 AdminUser 조회
  |-- 없음 -> 에러 401
  |
  v
bcrypt 비밀번호 검증
  |-- 불일치 -> 실패 횟수 증가 -> 에러 401
  |
  v
JWT 토큰 생성 (role: admin, store_id, sub: username)
  |
  v
출력: { access_token, token_type: "bearer" }
```

## 2. 메뉴 카테고리 CRUD

```
조회: store_id -> display_order 오름차순 정렬 -> 카테고리 목록
생성: store_id + name + display_order -> 카테고리
수정: category_id + name + display_order -> 소유권 확인 -> 수정
삭제: category_id -> 소유권 확인 -> 소속 메뉴 삭제 -> 카테고리 삭제
```

## 3. 메뉴 항목 CRUD

```
조회: store_id, category_id(선택) -> display_order 오름차순 -> 메뉴 목록
생성: 입력 검증 (price 100~10000000) -> 메뉴 항목 생성
수정: 입력 검증 -> 소유권 확인 -> 수정
삭제: 소유권 확인 -> 삭제
순서 변경: item_ids 배열 -> 순서대로 display_order 재할당 (0, 1, 2, ...)
```

## 4. 테이블 생성 플로우

```
입력: table_number, password
  |
  v
store_id + table_number 중복 확인
  |-- 중복 -> 에러 409
  |
  v
Table 생성 (password_hash = bcrypt(password))
  |
  v
출력: 테이블 정보
```

## 5. 테이블 이용 완료 플로우

```
입력: table_id
  |
  v
활성 세션 조회
  |-- 없음 -> 에러 "활성 세션이 없습니다"
  |
  v
세션 종료 (is_active=False, completed_at=now)
  |
  v
SSE 이벤트 발행 (table:completed)
  |
  v
출력: 성공
```

## 6. 주문 상태 변경 플로우

```
입력: order_id, new_status
  |
  v
주문 조회 + 매장 소유권 확인
  |-- 없음 -> 에러 404
  |
  v
상태 전이 검증
  |-- pending -> preparing: OK
  |-- preparing -> completed: OK
  |-- 기타 -> 에러 "잘못된 상태 변경입니다"
  |
  v
상태 업데이트
  |
  v
SSE 이벤트 발행 (order:status)
  |
  v
출력: 변경된 주문
```

## 7. 주문 삭제 플로우

```
입력: order_id
  |
  v
주문 조회 + 매장 소유권 확인
  |
  v
OrderItem 삭제 -> Order 삭제
  |
  v
SSE 이벤트 발행 (order:deleted)
  |
  v
출력: 성공
```

## 8. 테이블 그룹 생성 플로우

```
입력: table_ids[], master_table_id
  |
  v
검증
  |-- table_ids 2개 미만 -> 에러
  |-- 이미 그룹 소속 테이블 있음 -> 에러
  |-- master_table_id가 table_ids에 없음 -> 에러
  |-- 다른 매장 테이블 포함 -> 에러
  |
  v
TableGroup 생성
  |
  v
각 테이블에 group_id 할당
  |
  v
SSE 이벤트 발행 (group:changed)
  |
  v
출력: 그룹 정보
```

## 9. SSE 연결 관리

```
연결: JWT 토큰 검증 -> role/store_id 추출 -> 연결 풀 등록

브로드캐스트:
  - broadcast_to_store(store_id, event): 해당 매장 관리자 연결에 전송
  - broadcast_to_group(group_id, event): 해당 그룹 고객 연결에 전송

연결 해제: 연결 풀에서 제거
```

## 10. 주문 번호 생성 로직

```
get_next_order_number(store_id):
  해당 매장의 마지막 주문 조회
  |-- 없음 -> "ORD-001"
  |-- 있음 -> 번호 추출 -> +1 -> "ORD-{번호:03d}"
```

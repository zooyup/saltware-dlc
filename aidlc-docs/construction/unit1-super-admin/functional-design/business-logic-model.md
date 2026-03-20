# Unit 1 - 비즈니스 로직 모델

## 1. 슈퍼 관리자 로그인 플로우

```
입력: username, password
  |
  v
로그인 시도 횟수 확인
  |-- 5회 이상 실패 & 1분 미경과 -> 에러: "너무 많은 시도. 잠시 후 다시 시도하세요"
  |
  v
환경변수 계정과 비교
  |-- 불일치 -> 실패 횟수 증가 -> 에러: "사용자명 또는 비밀번호가 올바르지 않습니다"
  |
  v
JWT 토큰 생성 (role: super_admin, exp: 16h)
  |
  v
실패 횟수 리셋
  |
  v
출력: { access_token, token_type: "bearer" }
```

## 2. 매장 생성 플로우

```
입력: store_code, admin_username, admin_password
  |
  v
입력 검증
  |-- store_code 형식 오류 -> 에러: "매장 코드는 영문 소문자, 숫자, 하이픈만 사용 가능합니다"
  |-- store_code 중복 -> 에러: "이미 존재하는 매장 코드입니다"
  |-- admin_password 4자 미만 -> 에러: "비밀번호는 최소 4자 이상이어야 합니다"
  |
  v
Store 레코드 생성 (store_code, name=store_code, is_active=True)
  |
  v
AdminUser 레코드 생성 (store_id, username, password_hash=bcrypt(password))
  |
  v
출력: { store 정보, admin_username }
```

## 3. 매장 목록 조회 플로우

```
입력: (없음, 슈퍼 관리자 JWT 필요)
  |
  v
전체 매장 목록 조회 (생성일 역순)
  |
  v
출력: [{ id, store_code, name, is_active, created_at, admin_username }]
```

## 4. 매장 활성/비활성 토글 플로우

```
입력: store_id
  |
  v
매장 존재 확인
  |-- 없음 -> 에러: "매장을 찾을 수 없습니다"
  |
  v
is_active 반전 (True -> False, False -> True)
  |
  v
출력: { store 정보 (변경된 상태 포함) }
```

## 5. 매장 삭제 플로우

```
입력: store_id
  |
  v
매장 존재 확인
  |-- 없음 -> 에러: "매장을 찾을 수 없습니다"
  |
  v
AdminUser 삭제 (해당 매장)
  |
  v
Store 삭제
  |
  v
출력: { message: "매장이 삭제되었습니다" }
```

## 6. 로그인 시도 제한 로직

```
저장소: 인메모리 딕셔너리 { identifier: { count, last_attempt_time } }

check_login_attempts(identifier):
  |-- 기록 없음 -> 허용
  |-- count < 5 -> 허용
  |-- count >= 5 & (현재 - last_attempt_time) > 60초 -> 허용 (리셋)
  |-- count >= 5 & (현재 - last_attempt_time) <= 60초 -> 차단

record_failure(identifier):
  count += 1, last_attempt_time = 현재

reset_attempts(identifier):
  기록 삭제
```

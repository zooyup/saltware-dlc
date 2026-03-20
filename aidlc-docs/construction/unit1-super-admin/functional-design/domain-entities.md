# Unit 1 - 도메인 엔티티

## Store (매장)

| 필드 | 타입 | 필수 | 설명 |
|------|------|------|------|
| id | Integer (PK) | 자동 | 내부 식별자 |
| store_code | String(50) | O | 매장 고유 식별 코드 (로그인 시 사용) |
| name | String(100) | O | 매장 이름 (= store_code와 동일하게 초기 설정) |
| is_active | Boolean | O | 활성 상태 (기본값: True) |
| created_at | DateTime | 자동 | 생성 시각 |
| updated_at | DateTime | 자동 | 수정 시각 |

### 제약 조건
- store_code는 시스템 전체에서 고유 (UNIQUE)
- store_code는 영문/숫자/하이픈만 허용

---

## AdminUser (매장 관리자)

| 필드 | 타입 | 필수 | 설명 |
|------|------|------|------|
| id | Integer (PK) | 자동 | 내부 식별자 |
| store_id | Integer (FK -> Store) | O | 소속 매장 |
| username | String(50) | O | 사용자명 |
| password_hash | String(255) | O | bcrypt 해시된 비밀번호 |
| created_at | DateTime | 자동 | 생성 시각 |

### 제약 조건
- (store_id, username) 조합이 고유 (UNIQUE)
- 하나의 매장에 하나의 관리자 (MVP)

---

## 엔티티 관계

```
Store (1) --- (1) AdminUser
  매장 하나당 관리자 하나 (MVP)
```

---

## SuperAdmin (슈퍼 관리자)

DB에 저장하지 않음. 환경변수로 관리:
- `SUPER_ADMIN_USERNAME`: 슈퍼 관리자 사용자명
- `SUPER_ADMIN_PASSWORD`: 슈퍼 관리자 비밀번호

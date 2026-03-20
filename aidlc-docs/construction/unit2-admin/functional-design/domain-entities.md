# Unit 2 - 도메인 엔티티

## MenuCategory (메뉴 카테고리)

| 필드 | 타입 | 필수 | 설명 |
|------|------|------|------|
| id | Integer (PK) | 자동 | 내부 식별자 |
| store_id | Integer (FK -> Store) | O | 소속 매장 |
| name | String(100) | O | 카테고리명 |
| display_order | Integer | O | 노출 순서 (기본값: 0) |
| created_at | DateTime | 자동 | 생성 시각 |

---

## MenuItem (메뉴 항목)

| 필드 | 타입 | 필수 | 설명 |
|------|------|------|------|
| id | Integer (PK) | 자동 | 내부 식별자 |
| store_id | Integer (FK -> Store) | O | 소속 매장 |
| category_id | Integer (FK -> MenuCategory) | O | 소속 카테고리 |
| name | String(100) | O | 메뉴명 |
| price | Integer | O | 가격 (원) |
| description | String(500) | X | 메뉴 설명 |
| image_url | String(500) | X | 이미지 외부 URL |
| display_order | Integer | O | 노출 순서 (기본값: 0) |
| is_available | Boolean | O | 판매 가능 여부 (기본값: True) |
| created_at | DateTime | 자동 | 생성 시각 |

---

## Table (테이블)

| 필드 | 타입 | 필수 | 설명 |
|------|------|------|------|
| id | Integer (PK) | 자동 | 내부 식별자 |
| store_id | Integer (FK -> Store) | O | 소속 매장 |
| table_number | Integer | O | 테이블 번호 |
| password_hash | String(255) | O | bcrypt 해시된 비밀번호 |
| group_id | Integer (FK -> TableGroup) | X | 그룹 ID (그룹 소속 시) |
| created_at | DateTime | 자동 | 생성 시각 |

### 제약 조건
- (store_id, table_number) 고유

---

## TableGroup (테이블 그룹)

| 필드 | 타입 | 필수 | 설명 |
|------|------|------|------|
| id | Integer (PK) | 자동 | 내부 식별자 |
| store_id | Integer (FK -> Store) | O | 소속 매장 |
| master_table_id | Integer (FK -> Table) | O | 대표 테이블 |
| created_at | DateTime | 자동 | 생성 시각 |

---

## TableSession (테이블 세션)

| 필드 | 타입 | 필수 | 설명 |
|------|------|------|------|
| id | Integer (PK) | 자동 | 내부 식별자 |
| table_id | Integer (FK -> Table) | O | 소속 테이블 |
| store_id | Integer (FK -> Store) | O | 소속 매장 |
| is_active | Boolean | O | 활성 상태 (기본값: True) |
| started_at | DateTime | 자동 | 세션 시작 시각 |
| completed_at | DateTime | X | 이용 완료 시각 |

---

## Order (주문)

| 필드 | 타입 | 필수 | 설명 |
|------|------|------|------|
| id | Integer (PK) | 자동 | 내부 식별자 |
| store_id | Integer (FK -> Store) | O | 소속 매장 |
| table_id | Integer (FK -> Table) | O | 주문 테이블 |
| session_id | Integer (FK -> TableSession) | O | 소속 세션 |
| order_number | String(20) | 자동 | 주문 번호 (매장별 순번) |
| status | String(20) | O | 상태: pending / preparing / completed |
| total_amount | Integer | O | 총 주문 금액 |
| created_at | DateTime | 자동 | 주문 시각 |

---

## OrderItem (주문 항목)

| 필드 | 타입 | 필수 | 설명 |
|------|------|------|------|
| id | Integer (PK) | 자동 | 내부 식별자 |
| order_id | Integer (FK -> Order) | O | 소속 주문 |
| menu_item_id | Integer (FK -> MenuItem) | O | 메뉴 항목 |
| menu_name | String(100) | O | 주문 시점 메뉴명 (스냅샷) |
| quantity | Integer | O | 수량 |
| unit_price | Integer | O | 주문 시점 단가 (스냅샷) |

---

## 엔티티 관계

```
Store (1) --- (*) MenuCategory (1) --- (*) MenuItem
Store (1) --- (*) Table
Store (1) --- (*) TableGroup
Table (*) --- (0..1) TableGroup
Table (1) --- (*) TableSession
TableSession (1) --- (*) Order (1) --- (*) OrderItem
OrderItem (*) --- (1) MenuItem
```

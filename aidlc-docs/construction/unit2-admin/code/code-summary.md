# Unit 2 코드 생성 요약

## 생성/수정된 파일

### 백엔드 모델 (3개)
- `backend/app/menu/models.py` - MenuCategory, MenuItem
- `backend/app/table/models.py` - Table, TableGroup, TableSession
- `backend/app/order/models.py` - Order, OrderItem

### 백엔드 수정 (3개)
- `backend/app/database.py` - 모든 모델 import 추가
- `backend/app/auth/services.py` - authenticate_admin() 추가
- `backend/app/auth/routes.py` - 매장 관리자 로그인 API 추가

### 백엔드 신규 컴포넌트 (9개)
- `backend/app/menu/schemas.py`, `services.py`, `routes.py`
- `backend/app/table/schemas.py`, `services.py`, `routes.py`
- `backend/app/order/schemas.py`, `services.py`, `routes.py`

### 백엔드 SSE (2개)
- `backend/app/sse/manager.py` - SSE 연결 관리자
- `backend/app/sse/routes.py` - SSE 연결 엔드포인트

### 백엔드 main.py (수정)
- 4개 라우터 추가 (menu, table, order, sse)

### 프론트엔드 (7개)
- `frontend/src/pages/admin/LoginPage.jsx`
- `frontend/src/pages/admin/DashboardPage.jsx` (SSE 실시간 주문 모니터링)
- `frontend/src/pages/admin/MenuManagementPage.jsx`
- `frontend/src/pages/admin/TableManagementPage.jsx`
- `frontend/src/pages/admin/components/AdminHeader.jsx`
- `frontend/src/hooks/useSSE.js`
- `frontend/src/App.jsx` (관리자 라우트 추가)

## 신규 API 엔드포인트
| 메서드 | 경로 | 기능 |
|--------|------|------|
| POST | `/api/v1/auth/admin/login` | 매장 관리자 로그인 |
| GET/POST/PUT/DELETE | `/api/v1/menus/categories/*` | 카테고리 CRUD |
| GET/POST/PUT/DELETE | `/api/v1/menus/items/*` | 메뉴 항목 CRUD |
| PATCH | `/api/v1/menus/items/reorder` | 메뉴 순서 변경 |
| GET/POST/DELETE | `/api/v1/tables/*` | 테이블 CRUD |
| POST | `/api/v1/tables/{id}/complete` | 이용 완료 |
| GET/POST/DELETE | `/api/v1/tables/groups/*` | 그룹 관리 |
| POST | `/api/v1/orders` | 주문 생성 |
| GET | `/api/v1/orders/admin` | 관리자 주문 조회 |
| PATCH | `/api/v1/orders/{id}/status` | 주문 상태 변경 |
| DELETE | `/api/v1/orders/{id}` | 주문 삭제 |
| GET | `/api/v1/orders/history` | 과거 이력 조회 |
| GET | `/api/v1/sse/connect` | SSE 연결 |

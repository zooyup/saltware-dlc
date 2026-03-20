# 테이블오더 서비스 - Application Design (통합 문서)

## 1. 설계 결정 요약

| 항목 | 결정 |
|------|------|
| 백엔드 구조 | 기능별 분리 (도메인별 디렉토리) |
| 프론트엔드 상태 관리 | React Context API |
| SSE 패턴 | 단일 엔드포인트, 이벤트 타입으로 분류 |
| API 버전 관리 | `/api/v1/` 접두사 |
| ORM | SQLModel |

---

## 2. 프로젝트 구조

```
aidlc-table-order/
+-- backend/
|   +-- app/
|   |   +-- main.py              (FastAPI 앱 진입점)
|   |   +-- config.py            (환경설정)
|   |   +-- database.py          (DB 연결 설정)
|   |   +-- auth/
|   |   |   +-- models.py
|   |   |   +-- routes.py
|   |   |   +-- services.py
|   |   |   +-- schemas.py
|   |   +-- store/
|   |   |   +-- models.py
|   |   |   +-- routes.py
|   |   |   +-- services.py
|   |   |   +-- schemas.py
|   |   +-- menu/
|   |   |   +-- models.py
|   |   |   +-- routes.py
|   |   |   +-- services.py
|   |   |   +-- schemas.py
|   |   +-- order/
|   |   |   +-- models.py
|   |   |   +-- routes.py
|   |   |   +-- services.py
|   |   |   +-- schemas.py
|   |   +-- table/
|   |   |   +-- models.py
|   |   |   +-- routes.py
|   |   |   +-- services.py
|   |   |   +-- schemas.py
|   |   +-- cart/
|   |   |   +-- models.py
|   |   |   +-- routes.py
|   |   |   +-- services.py
|   |   |   +-- schemas.py
|   |   +-- sse/
|   |       +-- routes.py
|   |       +-- services.py
|   |       +-- manager.py       (연결 관리)
|   +-- requirements.txt
|   +-- tests/
+-- frontend/
|   +-- src/
|   |   +-- App.jsx
|   |   +-- main.jsx
|   |   +-- api/                 (API 호출 함수)
|   |   +-- contexts/            (React Context 정의)
|   |   +-- hooks/               (커스텀 훅)
|   |   +-- components/          (공통 컴포넌트)
|   |   +-- pages/
|   |   |   +-- customer/        (고객용 페이지)
|   |   |   +-- admin/           (매장 관리자 페이지)
|   |   |   +-- super-admin/     (슈퍼 관리자 페이지)
|   |   +-- styles/              (Tailwind 설정)
|   +-- package.json
|   +-- vite.config.js
|   +-- tailwind.config.js
+-- aidlc-docs/                  (문서만)
```

---

## 3. 컴포넌트 요약

### 백엔드 (7개 도메인)
1. **auth** - 3단계 인증 (슈퍼 관리자/매장 관리자/테이블), JWT 토큰
2. **store** - 매장 CRUD, 활성/비활성 관리
3. **menu** - 카테고리/메뉴 항목 CRUD, 순서 관리
4. **order** - 주문 생성/상태 관리/이력 관리
5. **table** - 테이블 설정/세션 관리/그룹 제어
6. **cart** - 그룹 장바구니 중앙 관리, 주문 잠금
7. **sse** - SSE 연결 관리, 이벤트 브로드캐스팅

### 프론트엔드 (3개 앱)
1. **CustomerApp** (`/customer/*`) - 메뉴 조회, 장바구니, 주문, 그룹 주문
2. **AdminApp** (`/admin/*`) - 주문 모니터링, 테이블/메뉴 관리
3. **SuperAdminApp** (`/super-admin/*`) - 매장 관리

---

## 4. 핵심 통신 패턴

### REST API (동기)
- 모든 CRUD 및 비즈니스 로직 처리
- JWT 토큰 기반 인증 (Authorization 헤더)

### SSE (비동기, 서버 -> 클라이언트)
- 단일 엔드포인트: `/api/v1/sse/connect`
- 이벤트 타입으로 분류: `order:new`, `cart:updated`, `group:changed` 등
- 역할별 필터링: 관리자는 주문 이벤트, 고객은 장바구니/그룹 이벤트

### 인증 체계
```
슈퍼 관리자: 환경변수 고정 계정 -> JWT (role: super_admin)
매장 관리자: store_id + username + password -> JWT (role: admin)
테이블 고객: store_id + table_number + password -> JWT (role: table)
```

---

## 5. 상세 문서 참조

- **컴포넌트 상세**: [components.md](components.md)
- **메서드 시그니처**: [component-methods.md](component-methods.md)
- **서비스 레이어**: [services.md](services.md)
- **의존 관계**: [component-dependency.md](component-dependency.md)

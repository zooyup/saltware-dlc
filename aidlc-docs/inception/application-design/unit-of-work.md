# Unit of Work 정의

## 분해 전략
- **방식**: 기능 흐름 순서 (역할별 백엔드+프론트엔드 통합)
- **근거**: 각 유닛 완료 시 눈에 보이는 결과물 즉시 확인 가능
- **아키텍처**: 모놀리스 (단일 FastAPI 백엔드 + 단일 React 프론트엔드)

---

## Unit 1: 프로젝트 기반 + 슈퍼 관리자

### 목적
프로젝트 초기 설정과 슈퍼 관리자 기능을 완성하여, 매장을 생성할 수 있는 상태까지 구현

### 범위
**백엔드:**
- 프로젝트 초기 설정 (FastAPI 앱, DB 연결, 환경설정)
- SQLModel 기반 DB 스키마 (Store, AdminUser, SuperAdmin 관련)
- auth 컴포넌트: 슈퍼 관리자 인증 (환경변수 고정 계정, JWT)
- store 컴포넌트: 매장 CRUD, 활성/비활성 토글

**프론트엔드:**
- 프로젝트 초기 설정 (React + Vite + Tailwind CSS)
- 라우팅 설정 (react-router-dom)
- SuperAdminApp (`/super-admin/*`)
  - 로그인 페이지
  - 매장 대시보드 (목록, 생성, 활성/비활성, 삭제)

### 완료 기준
- 슈퍼 관리자 로그인 후 매장 생성/관리가 가능한 상태

---

## Unit 2: 매장 관리자 (메뉴 + 테이블 + 주문 모니터링)

### 목적
매장 관리자가 로그인하여 메뉴를 등록하고, 테이블을 설정하고, 주문을 모니터링할 수 있는 상태까지 구현

### 범위
**백엔드:**
- DB 스키마 (MenuCategory, MenuItem, Table, TableGroup, Order, OrderItem, OrderHistory, TableSession)
- auth 컴포넌트 확장: 매장 관리자 인증
- menu 컴포넌트: 카테고리/메뉴 항목 CRUD, 순서 관리
- table 컴포넌트: 테이블 설정, 세션 관리, 그룹 생성/해제
- order 컴포넌트: 주문 상태 변경, 주문 삭제, 과거 이력 조회
- sse 컴포넌트: SSE 연결 관리, 관리자 주문 알림 브로드캐스트

**프론트엔드:**
- AdminApp (`/admin/*`)
  - 로그인 페이지
  - 실시간 주문 모니터링 대시보드 (POS 스타일, SSE 연동)
  - 메뉴 관리 페이지 (카테고리/메뉴 CRUD)
  - 테이블 관리 (초기 설정, 세션 관리, 그룹 제어)
  - 과거 주문 내역 조회

### 완료 기준
- 매장 관리자가 메뉴 등록, 테이블 설정, 주문 상태 관리가 가능한 상태

---

## Unit 3: 고객 (메뉴 조회 + 장바구니 + 주문 + 그룹 주문)

### 목적
고객이 테이블에서 메뉴를 조회하고, 장바구니에 담고, 주문하고, 그룹 주문까지 가능한 상태로 완성

### 범위
**백엔드:**
- auth 컴포넌트 확장: 테이블 태블릿 인증
- order 컴포넌트 확장: 주문 생성 (세션 자동 시작), 현재 세션 주문 조회 (무한 스크롤)
- cart 컴포넌트: 그룹 장바구니 CRUD, 주문 잠금/해제
- sse 컴포넌트 확장: 고객용 장바구니 동기화, 그룹 변경 이벤트

**프론트엔드:**
- CustomerApp (`/customer/*`)
  - 테이블 태블릿 로그인 (자동 로그인)
  - 메뉴 조회 (사이드바 카테고리 + 그리드 메뉴, 80x80px 썸네일)
  - 플로팅 장바구니 버튼 + 오버레이
  - 주문 확정 및 결과 (5초 후 자동 이동)
  - 주문 내역 (무한 스크롤)
  - 그룹 주문 (SSE 장바구니 동기화, 주문 잠금, 그룹 상태 바)
- 호프집/회식 다크 테마 적용

### 완료 기준
- 고객이 테이블에서 메뉴 조회, 주문, 그룹 주문까지 전체 플로우가 동작하는 상태

---

## 코드 조직 전략 (Greenfield)

```
aidlc-table-order/
+-- backend/
|   +-- app/
|   |   +-- main.py
|   |   +-- config.py
|   |   +-- database.py
|   |   +-- auth/
|   |   +-- store/
|   |   +-- menu/
|   |   +-- order/
|   |   +-- table/
|   |   +-- cart/
|   |   +-- sse/
|   +-- requirements.txt
|   +-- tests/
+-- frontend/
|   +-- src/
|   |   +-- App.jsx
|   |   +-- main.jsx
|   |   +-- api/
|   |   +-- contexts/
|   |   +-- hooks/
|   |   +-- components/
|   |   +-- pages/
|   |   |   +-- customer/
|   |   |   +-- admin/
|   |   |   +-- super-admin/
|   |   +-- styles/
|   +-- package.json
|   +-- vite.config.js
|   +-- tailwind.config.js
```

# Unit 2 - 프론트엔드 컴포넌트 설계 (매장 관리자)

## 페이지 구조

```
/admin/login          -> AdminLoginPage
/admin                -> AdminDashboardPage (주문 모니터링)
/admin/menu           -> MenuManagementPage
/admin/tables         -> TableManagementPage
```

---

## 1. AdminLoginPage

### 상태
- `storeCode`, `username`, `password`: string
- `error`: string | null
- `isLoading`: boolean

### 사용자 상호작용
1. 매장 코드, 사용자명, 비밀번호 입력
2. 로그인 -> JWT 저장 -> `/admin` 이동

### API: `POST /api/v1/auth/admin/login`

---

## 2. AdminDashboardPage (실시간 주문 모니터링)

### 컴포넌트 구조
```
AdminDashboardPage
  +-- AdminHeader (네비게이션: 대시보드 | 메뉴 관리 | 테이블 관리 | 로그아웃)
  +-- TableGrid (테이블별 카드 그리드)
      +-- TableCard (개별 테이블 카드)
          +-- 테이블 번호, 총 주문액
          +-- 최근 주문 미리보기 (최대 3개)
          +-- 주문 상태 뱃지
  +-- OrderDetailModal (주문 상세 모달)
      +-- 전체 주문 목록
      +-- 상태 변경 버튼 (대기중->준비중->완료)
      +-- 주문 삭제 버튼
      +-- 이용 완료 버튼
      +-- 과거 내역 버튼
  +-- OrderHistoryModal (과거 주문 내역)
```

### 상태
- `tables`: Table[] (테이블 + 주문 정보)
- `selectedTable`: Table | null
- `showHistory`: boolean
- `filterTableId`: number | null

### SSE 연동
- `/api/v1/sse/connect` 연결
- `order:new` -> 해당 테이블 카드에 주문 추가 + 하이라이트 애니메이션
- `order:status` -> 주문 상태 뱃지 업데이트
- `order:deleted` -> 해당 주문 제거
- `table:completed` -> 테이블 카드 리셋

### UI 스타일 (POS 컴팩트)
- 배경: 밝은 회색 (#f1f5f9)
- 카드: 흰색, 작은 패딩, 밀집 배열
- 신규 주문 하이라이트: 노란색 테두리 2초 깜빡임
- 테이블 번호: 굵은 글씨, 좌상단
- 총 주문액: 우상단, 파란색

---

## 3. MenuManagementPage

### 컴포넌트 구조
```
MenuManagementPage
  +-- AdminHeader
  +-- CategorySidebar (카테고리 목록 + 추가/수정/삭제)
  +-- MenuItemGrid (선택된 카테고리의 메뉴 목록)
      +-- MenuItemRow (메뉴 행: 이름, 가격, 설명, 이미지 URL)
      +-- 수정/삭제 버튼
  +-- MenuItemFormModal (메뉴 생성/수정 폼)
```

### 상태
- `categories`: Category[]
- `selectedCategoryId`: number | null
- `menuItems`: MenuItem[]
- `editingItem`: MenuItem | null

---

## 4. TableManagementPage

### 컴포넌트 구조
```
TableManagementPage
  +-- AdminHeader
  +-- TableList (테이블 목록)
      +-- 테이블 번호, 그룹 정보, 세션 상태
      +-- 이용 완료 버튼
  +-- TableCreateForm (테이블 추가 폼)
  +-- GroupManagement (그룹 관리)
      +-- 테이블 다중 선택
      +-- 그룹 생성 버튼 + 대표 테이블 선택
      +-- 기존 그룹 해제 버튼
```

---

## 5. AdminHeader (공통 네비게이션)

### 구조
- 왼쪽: 매장명
- 가운데: 탭 (대시보드 | 메뉴 관리 | 테이블 관리)
- 오른쪽: 로그아웃 버튼

### 현재 경로에 따라 활성 탭 하이라이트

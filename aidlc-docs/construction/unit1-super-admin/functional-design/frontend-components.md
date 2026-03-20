# Unit 1 - 프론트엔드 컴포넌트 설계

## 페이지 구조

```
/super-admin/login    -> SuperAdminLoginPage
/super-admin/         -> SuperAdminDashboard (매장 목록)
```

---

## 1. SuperAdminLoginPage

### 목적
슈퍼 관리자 로그인

### 컴포넌트 구조
- 로그인 폼 (사용자명, 비밀번호)
- 제출 버튼
- 에러 메시지 표시

### 상태
- `username`: string
- `password`: string
- `error`: string | null
- `isLoading`: boolean

### 사용자 상호작용
1. 사용자명과 비밀번호 입력
2. "로그인" 버튼 클릭
3. 성공 -> `/super-admin/` 으로 이동, JWT를 localStorage에 저장
4. 실패 -> 에러 메시지 표시

### API 연동
- `POST /api/v1/auth/super-admin/login` -> JWT 토큰

---

## 2. SuperAdminDashboard

### 목적
매장 목록 조회, 생성, 활성/비활성 토글, 삭제

### 컴포넌트 구조
```
SuperAdminDashboard
  +-- Header (제목 + 로그아웃 버튼)
  +-- StoreCreateForm (매장 생성 폼)
  +-- StoreTable (매장 목록 테이블)
      +-- StoreRow (매장 행)
          +-- 활성/비활성 토글 버튼
          +-- 삭제 버튼
  +-- ConfirmModal (삭제 확인 모달)
```

### 상태
- `stores`: Store[] (매장 목록)
- `isCreateFormOpen`: boolean
- `deleteTarget`: Store | null (삭제 대상)
- `isLoading`: boolean

### StoreCreateForm 필드
- `store_code`: string (매장 코드)
- `admin_username`: string (관리자 사용자명)
- `admin_password`: string (관리자 비밀번호)

### 폼 검증 규칙
- store_code: 필수, 영문 소문자/숫자/하이픈만, 2~50자
- admin_username: 필수, 영문/숫자만, 2~50자
- admin_password: 필수, 최소 4자

### 사용자 상호작용
1. 페이지 진입 시 매장 목록 자동 로드
2. "매장 추가" 버튼 -> 생성 폼 표시
3. 폼 작성 후 "생성" -> API 호출 -> 목록 갱신
4. 활성/비활성 토글 버튼 클릭 -> 즉시 상태 변경
5. "삭제" 클릭 -> 확인 모달 -> "확인" 클릭 -> 삭제 -> 목록 갱신
6. "로그아웃" -> localStorage 토큰 제거 -> 로그인 페이지 이동

### API 연동
- `GET /api/v1/stores` -> 매장 목록
- `POST /api/v1/stores` -> 매장 생성
- `PATCH /api/v1/stores/{store_id}/toggle` -> 활성/비활성 토글
- `DELETE /api/v1/stores/{store_id}` -> 매장 삭제

---

## 3. 공통 요소

### AuthContext (인증 컨텍스트)
- `token`: JWT 토큰
- `role`: 사용자 역할 (super_admin | admin | table)
- `isAuthenticated`: boolean
- `login(token)`: 토큰 저장
- `logout()`: 토큰 제거 + 리다이렉트

### ProtectedRoute
- JWT 토큰 없으면 로그인 페이지로 리다이렉트
- 역할 검사 (super_admin 페이지에 admin 접근 불가)

### API 클라이언트
- 기본 URL: `/api/v1`
- 모든 요청에 Authorization 헤더 자동 추가
- 401 응답 시 자동 로그아웃

---

## 4. UI 스타일 (슈퍼 관리자)

슈퍼 관리자는 시스템 관리용이므로 심플한 라이트 테마:
- 배경: 흰색 (#ffffff)
- 테이블 행: 밝은 회색 (#f8fafc) 교차
- 버튼 - 생성: 파란색 (#3b82f6)
- 버튼 - 삭제: 빨간색 (#ef4444)
- 버튼 - 토글 활성: 초록색 (#22c55e)
- 버튼 - 토글 비활성: 회색 (#9ca3af)

# Unit 1 Code Generation 계획 - 프로젝트 기반 + 슈퍼 관리자

## 유닛 컨텍스트
- **유닛**: Unit 1 - 프로젝트 기반 + 슈퍼 관리자
- **기능**: FR-SA01 (슈퍼 관리자 인증), FR-SA02 (매장 관리), FR-SA03 (슈퍼 관리자 UI)
- **의존**: 없음 (최초 유닛)
- **DB 엔티티**: Store, AdminUser

## 코드 위치
- **백엔드**: `/home/ec2-user/environment/aidlc-table-order/backend/`
- **프론트엔드**: `/home/ec2-user/environment/aidlc-table-order/frontend/`
- **문서**: `aidlc-docs/construction/unit1-super-admin/code/`

---

## 실행 단계

### Step 1: 백엔드 프로젝트 구조 생성
- [x] `backend/` 디렉토리 및 하위 구조 생성
- [x] `backend/requirements.txt` 생성 (FastAPI, SQLModel, uvicorn, python-jose, bcrypt, python-dotenv)
- [x] `backend/app/main.py` 생성 (FastAPI 앱 진입점)
- [x] `backend/app/config.py` 생성 (환경설정, 슈퍼 관리자 계정)
- [x] `backend/app/database.py` 생성 (SQLite + SQLModel 연결)
- [x] `backend/.env` 생성 (환경변수 템플릿)

### Step 2: 백엔드 auth 컴포넌트
- [x] `backend/app/auth/models.py` - AdminUser 모델
- [x] `backend/app/auth/schemas.py` - 로그인 요청/응답 스키마
- [x] `backend/app/auth/services.py` - 인증 서비스 (JWT, bcrypt, 로그인 시도 제한)
- [x] `backend/app/auth/routes.py` - 슈퍼 관리자 로그인 API
- [x] `backend/app/auth/dependencies.py` - JWT 검증 미들웨어, 역할 기반 권한

### Step 3: 백엔드 store 컴포넌트
- [x] `backend/app/store/models.py` - Store 모델
- [x] `backend/app/store/schemas.py` - 매장 요청/응답 스키마
- [x] `backend/app/store/services.py` - 매장 CRUD 서비스
- [x] `backend/app/store/routes.py` - 매장 관리 API

### Step 4: 백엔드 테스트
- [x] `backend/tests/test_auth.py` - 인증 비즈니스 로직 테스트
- [x] `backend/tests/test_store.py` - 매장 CRUD 테스트

### Step 5: 프론트엔드 프로젝트 구조 생성
- [x] Vite + React 프로젝트 초기화
- [x] Tailwind CSS 설정
- [x] `frontend/src/main.jsx` - 엔트리포인트
- [x] `frontend/src/App.jsx` - 라우팅 설정
- [x] `frontend/src/api/client.js` - API 클라이언트 (axios)
- [x] `frontend/src/contexts/AuthContext.jsx` - 인증 컨텍스트
- [x] `frontend/src/components/ProtectedRoute.jsx` - 보호된 라우트

### Step 6: 프론트엔드 슈퍼 관리자 페이지
- [x] `frontend/src/pages/super-admin/LoginPage.jsx` - 슈퍼 관리자 로그인
- [x] `frontend/src/pages/super-admin/DashboardPage.jsx` - 매장 대시보드
- [x] `frontend/src/pages/super-admin/components/StoreCreateForm.jsx` - 매장 생성 폼
- [x] `frontend/src/pages/super-admin/components/StoreTable.jsx` - 매장 목록 테이블
- [x] `frontend/src/pages/super-admin/components/ConfirmModal.jsx` - 삭제 확인 모달

### Step 7: 문서 및 배포
- [x] `aidlc-docs/construction/unit1-super-admin/code/code-summary.md` - 코드 요약 문서

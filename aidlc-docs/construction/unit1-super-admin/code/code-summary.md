# Unit 1 코드 생성 요약

## 생성된 파일 목록

### 백엔드 (14개 파일)
| 파일 | 목적 |
|------|------|
| `backend/requirements.txt` | Python 패키지 의존성 |
| `backend/.env` | 환경변수 (슈퍼 관리자 계정, DB, SECRET_KEY) |
| `backend/app/main.py` | FastAPI 앱 진입점, 라우터 등록, CORS |
| `backend/app/config.py` | 환경설정 로드 |
| `backend/app/database.py` | SQLite + SQLModel DB 연결 |
| `backend/app/auth/models.py` | AdminUser 모델 |
| `backend/app/auth/schemas.py` | 로그인 요청/응답 스키마 |
| `backend/app/auth/services.py` | 인증 로직 (JWT, bcrypt, 로그인 시도 제한) |
| `backend/app/auth/dependencies.py` | JWT 검증 미들웨어, 역할 기반 권한 |
| `backend/app/auth/routes.py` | 슈퍼 관리자 로그인 API |
| `backend/app/store/models.py` | Store 모델 |
| `backend/app/store/schemas.py` | 매장 요청/응답 스키마 + 입력 검증 |
| `backend/app/store/services.py` | 매장 CRUD 비즈니스 로직 |
| `backend/app/store/routes.py` | 매장 관리 API (CRUD + 토글) |

### 백엔드 테스트 (3개 파일)
| 파일 | 목적 |
|------|------|
| `backend/tests/conftest.py` | 테스트 설정 (인메모리 DB, TestClient) |
| `backend/tests/test_auth.py` | 인증 테스트 (로그인 성공/실패) |
| `backend/tests/test_store.py` | 매장 CRUD 테스트 (생성/중복/목록/토글/삭제/권한) |

### 프론트엔드 (10개 파일)
| 파일 | 목적 |
|------|------|
| `frontend/vite.config.js` | Vite 설정 (Tailwind, API 프록시) |
| `frontend/src/index.css` | Tailwind CSS 임포트 |
| `frontend/src/main.jsx` | 앱 진입점 (BrowserRouter, AuthProvider) |
| `frontend/src/App.jsx` | 라우팅 설정 |
| `frontend/src/api/client.js` | Axios API 클라이언트 (JWT 자동 첨부) |
| `frontend/src/contexts/AuthContext.jsx` | 인증 상태 관리 Context |
| `frontend/src/components/ProtectedRoute.jsx` | 보호된 라우트 |
| `frontend/src/pages/super-admin/LoginPage.jsx` | 슈퍼 관리자 로그인 페이지 |
| `frontend/src/pages/super-admin/DashboardPage.jsx` | 매장 대시보드 |
| `frontend/src/pages/super-admin/components/StoreCreateForm.jsx` | 매장 생성 폼 |
| `frontend/src/pages/super-admin/components/StoreTable.jsx` | 매장 목록 테이블 |
| `frontend/src/pages/super-admin/components/ConfirmModal.jsx` | 삭제 확인 모달 |

## API 엔드포인트
| 메서드 | 경로 | 기능 |
|--------|------|------|
| POST | `/api/v1/auth/super-admin/login` | 슈퍼 관리자 로그인 |
| GET | `/api/v1/stores` | 매장 목록 조회 |
| POST | `/api/v1/stores` | 매장 생성 |
| PATCH | `/api/v1/stores/{id}/toggle` | 매장 활성/비활성 토글 |
| DELETE | `/api/v1/stores/{id}` | 매장 삭제 |
| GET | `/api/v1/health` | 헬스 체크 |

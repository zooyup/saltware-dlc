# 빌드 안내

## 사전 요구사항
- Python 3.9+
- Node.js 18+
- npm

## 백엔드 빌드

### 1. 의존성 설치
```bash
cd backend
python3 -m pip install -r requirements.txt
python3 -m pip install eval_type_backport  # Python 3.9인 경우
```

### 2. 환경변수 설정
`backend/.env` 파일 확인:
```
DATABASE_URL=sqlite:///./tableorder.db
SECRET_KEY=your-secret-key-change-this-in-production
SUPER_ADMIN_USERNAME=superadmin
SUPER_ADMIN_PASSWORD=admin1234
```

### 3. 서버 실행
```bash
cd backend
python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 4. API 문서 확인
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 프론트엔드 빌드

### 1. 의존성 설치
```bash
cd frontend
npm install
```

### 2. 개발 서버 실행
```bash
npm run dev
```
- http://localhost:5173 에서 접속
- API 프록시 설정으로 `/api/*` 요청은 백엔드(8000)로 전달

### 3. 프로덕션 빌드
```bash
npm run build
```
- `frontend/dist/` 에 빌드 산출물 생성

## 접속 경로
| 화면 | URL |
|------|-----|
| 고객 로그인 | http://localhost:5173/customer/login |
| 고객 메뉴 | http://localhost:5173/customer |
| 매장 관리자 로그인 | http://localhost:5173/admin/login |
| 매장 관리자 대시보드 | http://localhost:5173/admin |
| 슈퍼 관리자 로그인 | http://localhost:5173/super-admin/login |
| 슈퍼 관리자 대시보드 | http://localhost:5173/super-admin |

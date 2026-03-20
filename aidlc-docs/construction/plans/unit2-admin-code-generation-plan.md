# Unit 2 Code Generation 계획 - 매장 관리자

## 실행 단계

### Step 1: 백엔드 모델 (menu, table, order)
- [ ] menu/models.py, table/models.py, order/models.py
- [ ] database.py에 모델 import 추가

### Step 2: 백엔드 auth 확장 (매장 관리자 로그인)
- [ ] auth/schemas.py 확장, auth/services.py 확장, auth/routes.py 확장

### Step 3: 백엔드 menu 컴포넌트
- [ ] menu/schemas.py, menu/services.py, menu/routes.py

### Step 4: 백엔드 table 컴포넌트
- [ ] table/schemas.py, table/services.py, table/routes.py

### Step 5: 백엔드 order 컴포넌트
- [ ] order/schemas.py, order/services.py, order/routes.py

### Step 6: 백엔드 SSE 컴포넌트
- [ ] sse/manager.py, sse/routes.py

### Step 7: 백엔드 main.py 라우터 등록
- [ ] main.py에 새 라우터 추가

### Step 8: 프론트엔드 관리자 페이지
- [ ] AdminLoginPage, AdminHeader, AdminDashboardPage
- [ ] MenuManagementPage, TableManagementPage
- [ ] App.jsx 라우트 추가

### Step 9: 문서
- [ ] code-summary.md

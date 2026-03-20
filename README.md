# Table Order Service

AI-DLC (AI-Driven Development Life Cycle)를 통해 설계부터 구현까지 완성한 **호프집/회식 전문 테이블오더 서비스**입니다.

## 서비스 소개

디지털 주문 시스템을 통해 고객에게는 편리한 주문 경험을, 매장 운영자에게는 효율적인 운영 환경을 제공하는 테이블오더 플랫폼입니다.

### 3단계 권한 구조

| 역할 | 설명 | 주요 기능 |
|------|------|-----------|
| **슈퍼 관리자** | 시스템 전체 관리 | 매장 생성/삭제, 활성/비활성 관리 |
| **매장 관리자** | 매장 운영 관리 | 메뉴 관리, 실시간 주문 모니터링, 테이블/그룹 관리 |
| **고객 (테이블)** | 테이블에서 주문 | 메뉴 조회, 장바구니, 주문, 그룹 주문 |

### 주요 기능

- **실시간 주문 모니터링** - SSE 기반으로 주문 즉시 반영 (POS 스타일 대시보드)
- **그룹 주문** - 단체 손님 여러 테이블을 묶어 장바구니 공유 및 통합 주문
- **그룹 완료** - 회식 끝나면 그룹 내 모든 테이블 한번에 정산
- **테이블 세션 관리** - 고객 교체 시 이전 주문 이력 자동 보관
- **자동 로그인** - 테이블 태블릿 1회 설정 후 자동 인증

## 기술 스택

| 영역 | 기술 |
|------|------|
| Backend | Python + FastAPI + SQLModel |
| Database | SQLite (MVP) |
| Frontend | React + Vite + Tailwind CSS 3 |
| Real-time | Server-Sent Events (SSE) |
| Auth | JWT (16시간 세션) |

## 프로젝트 구조

```
aidlc-table-order/
├── backend/
│   ├── app/
│   │   ├── main.py          # FastAPI 앱 진입점
│   │   ├── config.py         # 환경설정
│   │   ├── database.py       # DB 연결
│   │   ├── auth/             # 인증 (3단계 권한)
│   │   ├── store/            # 매장 관리
│   │   ├── menu/             # 메뉴/카테고리 CRUD
│   │   ├── order/            # 주문 생성/상태/이력
│   │   ├── table/            # 테이블/세션/그룹
│   │   ├── cart/             # 그룹 장바구니
│   │   └── sse/              # 실시간 이벤트
│   ├── static/menu-images/   # 메뉴 이미지
│   ├── tests/                # 테스트
│   ├── requirements.txt
│   └── .env
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   ├── super-admin/  # 슈퍼 관리자 UI
│   │   │   ├── admin/        # 매장 관리자 UI (POS 스타일)
│   │   │   └── customer/     # 고객 UI (호프집 다크 테마)
│   │   ├── api/              # API 클라이언트
│   │   ├── contexts/         # React Context (인증)
│   │   ├── hooks/            # useSSE 등
│   │   └── components/       # 공통 컴포넌트
│   ├── package.json
│   └── vite.config.js
└── aidlc-docs/               # AI-DLC 설계 문서
```

## 빠른 시작

### 사전 요구사항

- Python 3.9+
- Node.js 18+

### 백엔드 실행

```bash
cd backend
python3 -m pip install -r requirements.txt
python3 -m pip install eval_type_backport  # Python 3.9인 경우

# 서버 시작
python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 프론트엔드 실행

```bash
cd frontend
npm install

# 개발 서버 시작
npm run dev
```

### 샘플 데이터 입력

```bash
cd backend
python3 seed_data.py
```

## 접속 URL

| 화면 | URL | 계정 |
|------|-----|------|
| 슈퍼 관리자 | `/super-admin/login` | superadmin / admin1234 |
| 매장 관리자 | `/admin/login` | hophouse / admin / 1234 |
| 고객 (테이블) | `/customer/login` | hophouse / 테이블번호(1~5) / 1234 |
| API 문서 | `http://localhost:8000/docs` | - |

## API 엔드포인트

### 인증
| Method | Path | 설명 |
|--------|------|------|
| POST | `/api/v1/auth/super-admin/login` | 슈퍼 관리자 로그인 |
| POST | `/api/v1/auth/admin/login` | 매장 관리자 로그인 |
| POST | `/api/v1/auth/table/login` | 테이블 태블릿 인증 |

### 매장 관리 (슈퍼 관리자)
| Method | Path | 설명 |
|--------|------|------|
| GET/POST | `/api/v1/stores` | 매장 목록/생성 |
| PATCH | `/api/v1/stores/{id}/toggle` | 활성/비활성 토글 |
| DELETE | `/api/v1/stores/{id}` | 매장 삭제 |

### 메뉴 관리
| Method | Path | 설명 |
|--------|------|------|
| GET/POST/PUT/DELETE | `/api/v1/menus/categories/*` | 카테고리 CRUD |
| GET/POST/PUT/DELETE | `/api/v1/menus/items/*` | 메뉴 항목 CRUD |

### 주문
| Method | Path | 설명 |
|--------|------|------|
| POST | `/api/v1/orders/customer` | 고객 주문 생성 |
| GET | `/api/v1/orders/customer/session` | 고객 세션 주문 조회 |
| GET | `/api/v1/orders/admin` | 관리자 주문 조회 |
| PATCH | `/api/v1/orders/{id}/status` | 주문 상태 변경 |

### 테이블/그룹
| Method | Path | 설명 |
|--------|------|------|
| GET/POST/DELETE | `/api/v1/tables/*` | 테이블 CRUD |
| POST | `/api/v1/tables/{id}/complete` | 이용 완료 |
| POST/DELETE/GET | `/api/v1/tables/groups/*` | 그룹 관리 |
| POST | `/api/v1/tables/groups/{id}/complete` | 그룹 완료 |

### 실시간 통신
| Method | Path | 설명 |
|--------|------|------|
| GET | `/api/v1/sse/connect?token=JWT` | SSE 연결 |

## 스크린샷

### 고객 화면 (호프집 다크 테마)
- 왼쪽 사이드바 카테고리 + 오른쪽 메뉴 그리드
- 플로팅 장바구니 버튼 + 오버레이
- 주문 완료 후 5초 자동 이동

### 관리자 대시보드 (POS 스타일)
- 테이블별 카드 그리드 + 실시간 주문 업데이트
- 그룹 테이블 보라색 표시 + 그룹 합계 금액
- 주문 상태 변경 (대기중 > 준비중 > 완료)

## AI-DLC로 개발한 과정

이 프로젝트는 AI-DLC (AI-Driven Development Life Cycle) 워크플로우를 통해 개발되었습니다.

### INCEPTION PHASE
1. **Workspace Detection** - 신규 프로젝트 판별
2. **Requirements Analysis** - 요구사항 분석 (기술 스택, UI 디자인, 슈퍼 관리자 등)
3. **Workflow Planning** - 실행 계획 수립
4. **Application Design** - 컴포넌트/서비스/API 설계
5. **Units Generation** - 3개 유닛으로 분해 (슈퍼 관리자 > 매장 관리자 > 고객)

### CONSTRUCTION PHASE
6. **Unit 1** - 프로젝트 기반 + 슈퍼 관리자 (Functional Design + Code Generation)
7. **Unit 2** - 매장 관리자 (메뉴/테이블/주문/SSE)
8. **Unit 3** - 고객 (메뉴 조회/장바구니/주문/그룹 주문)
9. **Build and Test** - 백엔드 11개 테스트 통과, 프론트엔드 빌드 성공

설계 문서는 `aidlc-docs/` 디렉토리에서 확인할 수 있습니다.

## 라이선스

MIT License

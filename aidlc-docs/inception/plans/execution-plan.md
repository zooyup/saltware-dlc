# 실행 계획

## 상세 분석 요약

### 변경 영향 평가
- **사용자 대면 변경**: Yes - 고객용 주문 UI, 관리자 대시보드, 슈퍼 관리자 UI 신규 구축
- **구조적 변경**: Yes - 전체 시스템 신규 설계 (3단계 권한, SSE 실시간 통신)
- **데이터 모델 변경**: Yes - 10개 이상 엔티티 신규 설계 필요
- **API 변경**: Yes - 인증/메뉴/장바구니/주문/테이블/SSE 등 전체 API 신규 설계
- **NFR 영향**: 낮음 - MVP 수준, 로컬 배포, 기본 성능만 충족

### 위험 평가
- **위험 수준**: 중간
- **근거**: 신규 프로젝트라 기존 시스템 영향 없음, 그러나 SSE 실시간 통신과 그룹 주문 동기화의 복잡도가 있음
- **롤백 복잡도**: 낮음 (신규 프로젝트)
- **테스트 복잡도**: 중간 (SSE 실시간 기능 테스트 필요)

---

## 워크플로우 시각화

```mermaid
flowchart TD
    Start(["사용자 요청"])

    subgraph INCEPTION["INCEPTION PHASE"]
        WD["Workspace Detection<br/><b>완료</b>"]
        RA["Requirements Analysis<br/><b>완료</b>"]
        US["User Stories<br/><b>건너뜀</b>"]
        WP["Workflow Planning<br/><b>진행중</b>"]
        AD["Application Design<br/><b>실행</b>"]
        UG["Units Generation<br/><b>실행</b>"]
    end

    subgraph CONSTRUCTION["CONSTRUCTION PHASE"]
        FD["Functional Design<br/><b>실행 (유닛별)</b>"]
        NFRA["NFR Requirements<br/><b>건너뜀</b>"]
        NFRD["NFR Design<br/><b>건너뜀</b>"]
        ID["Infrastructure Design<br/><b>건너뜀</b>"]
        CG["Code Generation<br/><b>실행 (유닛별)</b>"]
        BT["Build and Test<br/><b>실행</b>"]
    end

    Start --> WD
    WD --> RA
    RA --> WP
    WP --> AD
    AD --> UG
    UG --> FD
    FD --> CG
    CG --> BT
    BT --> End(["완료"])

    style WD fill:#4CAF50,stroke:#1B5E20,stroke-width:3px,color:#fff
    style RA fill:#4CAF50,stroke:#1B5E20,stroke-width:3px,color:#fff
    style WP fill:#4CAF50,stroke:#1B5E20,stroke-width:3px,color:#fff
    style AD fill:#FFA726,stroke:#E65100,stroke-width:3px,stroke-dasharray: 5 5,color:#000
    style UG fill:#FFA726,stroke:#E65100,stroke-width:3px,stroke-dasharray: 5 5,color:#000
    style FD fill:#FFA726,stroke:#E65100,stroke-width:3px,stroke-dasharray: 5 5,color:#000
    style CG fill:#4CAF50,stroke:#1B5E20,stroke-width:3px,color:#fff
    style BT fill:#4CAF50,stroke:#1B5E20,stroke-width:3px,color:#fff
    style US fill:#BDBDBD,stroke:#424242,stroke-width:2px,stroke-dasharray: 5 5,color:#000
    style NFRA fill:#BDBDBD,stroke:#424242,stroke-width:2px,stroke-dasharray: 5 5,color:#000
    style NFRD fill:#BDBDBD,stroke:#424242,stroke-width:2px,stroke-dasharray: 5 5,color:#000
    style ID fill:#BDBDBD,stroke:#424242,stroke-width:2px,stroke-dasharray: 5 5,color:#000
    style INCEPTION fill:#BBDEFB,stroke:#1565C0,stroke-width:3px,color:#000
    style CONSTRUCTION fill:#C8E6C9,stroke:#2E7D32,stroke-width:3px,color:#000
    style Start fill:#CE93D8,stroke:#6A1B9A,stroke-width:3px,color:#000
    style End fill:#CE93D8,stroke:#6A1B9A,stroke-width:3px,color:#000
    linkStyle default stroke:#333,stroke-width:2px
```

### 텍스트 대안 (다이어그램 미지원 시)
```
INCEPTION PHASE:
  [완료] Workspace Detection
  [완료] Requirements Analysis
  [건너뜀] User Stories
  [진행중] Workflow Planning
  [실행] Application Design
  [실행] Units Generation

CONSTRUCTION PHASE (유닛별 반복):
  [실행] Functional Design
  [건너뜀] NFR Requirements
  [건너뜀] NFR Design
  [건너뜀] Infrastructure Design
  [실행] Code Generation
  [실행] Build and Test
```

---

## 실행할 단계

### INCEPTION PHASE
- [x] Workspace Detection (완료)
- [x] Requirements Analysis (완료)
- [x] User Stories - **건너뜀**
  - **사유**: 요구사항 문서가 충분히 상세하고, 사용자 유형이 명확 (슈퍼 관리자/매장 관리자/고객 3종). 별도 스토리 없이 진행 가능.
- [x] Workflow Planning (진행중)
- [ ] Application Design - **실행**
  - **사유**: 신규 프로젝트로 컴포넌트 구조, 서비스 레이어, API 설계가 필요. 3단계 권한 구조와 SSE 실시간 통신 아키텍처를 사전 설계해야 함.
- [ ] Units Generation - **실행**
  - **사유**: 복잡한 시스템으로 백엔드/프론트엔드/실시간 통신 등 여러 작업 단위로 분해 필요.

### CONSTRUCTION PHASE (유닛별 반복)
- [ ] Functional Design - **실행**
  - **사유**: 각 유닛별 상세 데이터 모델, 비즈니스 로직, API 스펙 설계 필요.
- [ ] NFR Requirements - **건너뜀**
  - **사유**: MVP 로컬 배포로 NFR이 단순. 기본 성능 요구사항은 이미 requirements.md에 정의됨.
- [ ] NFR Design - **건너뜀**
  - **사유**: NFR Requirements가 건너뛰어지므로 NFR Design도 불필요.
- [ ] Infrastructure Design - **건너뜀**
  - **사유**: 로컬 환경 배포로 클라우드 인프라 설계 불필요.
- [ ] Code Generation - **실행** (항상)
  - **사유**: 실제 코드 구현 필요.
- [ ] Build and Test - **실행** (항상)
  - **사유**: 빌드 및 테스트 수행 필요.

### OPERATIONS PHASE
- [ ] Operations - **플레이스홀더** (향후 확장)

---

## 성공 기준
- **주요 목표**: 호프집/회식 전문 테이블오더 MVP 완성
- **핵심 산출물**:
  - FastAPI 백엔드 서버 (REST API + SSE)
  - React 프론트엔드 (고객용 + 관리자용 + 슈퍼 관리자용)
  - SQLite 데이터베이스 스키마 및 초기 데이터
  - 핵심 비즈니스 로직 단위 테스트
- **품질 기준**:
  - 모든 API 엔드포인트 정상 동작
  - SSE 실시간 주문 알림 2초 이내 전달
  - 그룹 주문 장바구니 동기화 정상 동작
  - 3단계 권한 (슈퍼 관리자/매장 관리자/고객) 분리 동작

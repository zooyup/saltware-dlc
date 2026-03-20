# Application Design 계획

## 설계 범위
테이블오더 서비스의 고수준 컴포넌트 식별, 서비스 레이어 설계, 컴포넌트 간 의존 관계 정의

## 설계 단계

### Part 1: 설계 질문

- [x] 사용자 질문 수집 및 분석
- [x] 모호한 답변에 대한 후속 질문 (Q1 백엔드 구조, Q5 ORM 설명 제공)

### Part 2: 설계 산출물 생성

- [x] components.md 생성 - 컴포넌트 정의 및 책임
- [x] component-methods.md 생성 - 메서드 시그니처
- [x] services.md 생성 - 서비스 정의 및 오케스트레이션
- [x] component-dependency.md 생성 - 의존 관계 및 통신 패턴
- [x] application-design.md 생성 - 통합 설계 문서
- [x] 설계 완전성 및 일관성 검증

---

## 설계 질문

아래 질문에 답변해 주세요. 각 [Answer]: 뒤에 선택 문자를 입력해 주세요.

---

## Question 1
백엔드 프로젝트 구조를 어떻게 구성할까요?

A) 기능별 분리 - `auth/`, `menu/`, `order/`, `table/`, `sse/` 등 도메인별 디렉토리
B) 레이어별 분리 - `models/`, `routes/`, `services/`, `schemas/` 등 계층별 디렉토리
C) 혼합 방식 - 최상위는 레이어별, 내부는 기능별로 분리
D) 기타 (아래 [Answer]: 태그 뒤에 설명해 주세요)

[Answer]: D, 개발자가 실력 부족으로 인해 설명이 필요함, 비교해주세요

## Question 2
프론트엔드 상태 관리 방식은 어떻게 할까요?

A) React Context API만 사용 (가볍고 단순, MVP에 적합)
B) Zustand 사용 (가벼운 상태 관리 라이브러리)
C) Redux Toolkit 사용 (강력하지만 보일러플레이트 많음)
D) 기타 (아래 [Answer]: 태그 뒤에 설명해 주세요)

[Answer]: A

## Question 3
SSE(Server-Sent Events) 연결 관리 패턴은 어떻게 할까요?

A) 단일 SSE 연결 - 하나의 엔드포인트에서 모든 이벤트 타입을 전송 (주문 알림 + 장바구니 동기화)
B) 분리 SSE 연결 - 용도별 별도 엔드포인트 (관리자 주문 알림용 1개 + 고객 그룹 장바구니용 1개)
C) 기타 (아래 [Answer]: 태그 뒤에 설명해 주세요)

[Answer]: A

## Question 4
API 버전 관리가 필요한가요?

A) 불필요 - MVP이므로 버전 없이 `/api/` 로 시작
B) 필요 - `/api/v1/` 형태로 시작하여 향후 확장 대비
C) 기타 (아래 [Answer]: 태그 뒤에 설명해 주세요)

[Answer]: B

## Question 5
ORM(Object-Relational Mapping) 선택은?

A) SQLAlchemy (Python 표준 ORM, 기능 풍부)
B) Tortoise ORM (비동기 지원, FastAPI와 잘 맞음)
C) SQLModel (FastAPI 제작자가 만든 SQLAlchemy + Pydantic 통합)
D) 기타 (아래 [Answer]: 태그 뒤에 설명해 주세요)

[Answer]: D, ORM에 대한 설명과 각 보기에 대한 설명이 필요

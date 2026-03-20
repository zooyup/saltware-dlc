# Unit of Work 의존 관계

## 의존 관계 매트릭스

| 유닛 | 의존 대상 | 관계 유형 | 설명 |
|------|-----------|-----------|------|
| Unit 1: 프로젝트 기반 + 슈퍼 관리자 | 없음 | - | 최초 유닛, 의존성 없음 |
| Unit 2: 매장 관리자 | Unit 1 | 필수 선행 | DB 스키마, auth 기반, Store 모델 필요 |
| Unit 3: 고객 | Unit 1, Unit 2 | 필수 선행 | auth/menu/table/order 컴포넌트 필요 |

## 구현 순서

```
Unit 1 (기반 + 슈퍼 관리자)
    |
    v
Unit 2 (매장 관리자)
    |
    v
Unit 3 (고객)
```

- 순차 실행 (각 유닛이 이전 유닛에 의존)
- 병렬 실행 불가

## 유닛 간 공유 요소

| 공유 요소 | 생성 유닛 | 사용 유닛 |
|-----------|-----------|-----------|
| DB 연결 및 SQLModel 설정 | Unit 1 | Unit 2, 3 |
| JWT 인증 미들웨어 | Unit 1 | Unit 2, 3 |
| Store 모델 | Unit 1 | Unit 2, 3 |
| React 프로젝트 설정 + 라우팅 | Unit 1 | Unit 2, 3 |
| Tailwind CSS 테마 | Unit 1 | Unit 2, 3 |
| Menu/Table/Order 모델 | Unit 2 | Unit 3 |
| SSE 연결 관리자 | Unit 2 | Unit 3 |

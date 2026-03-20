# Application Design 보충 설명 및 후속 질문

---

## 1. 백엔드 프로젝트 구조 비교

### A) 기능별 분리 (도메인별)
```
backend/
  auth/
    models.py      (인증 관련 DB 모델)
    routes.py      (인증 API 엔드포인트)
    services.py    (인증 비즈니스 로직)
    schemas.py     (요청/응답 데이터 형식)
  menu/
    models.py
    routes.py
    services.py
    schemas.py
  order/
    models.py
    routes.py
    services.py
    schemas.py
```
- **장점**: 관련 코드가 한 폴더에 모여있어 기능 단위로 파악하기 쉬움. "주문 관련 코드 어디있지?" -> `order/` 폴더만 보면 됨
- **단점**: 기능 간 공유 코드 위치가 애매할 수 있음

### B) 레이어별 분리 (계층별)
```
backend/
  models/
    auth.py
    menu.py
    order.py
  routes/
    auth.py
    menu.py
    order.py
  services/
    auth.py
    menu.py
    order.py
  schemas/
    auth.py
    menu.py
    order.py
```
- **장점**: 같은 역할의 코드가 모여있음. DB 모델을 한번에 보고 싶으면 `models/` 폴더만 보면 됨
- **단점**: 하나의 기능을 수정하려면 여러 폴더를 왔다갔다 해야 함

### C) 혼합 방식
```
backend/
  models/
    auth.py
    menu.py
    order.py
  routes/
    auth/
      login.py
      register.py
    menu/
      crud.py
    order/
      create.py
      status.py
  services/
    auth_service.py
    menu_service.py
    order_service.py
```
- **장점**: 양쪽의 장점을 취할 수 있음
- **단점**: 구조가 복잡해질 수 있음

### AI 추천
**MVP에는 A) 기능별 분리를 추천합니다.**
- 기능을 추가/수정할 때 한 폴더만 보면 되어 직관적
- FastAPI 프로젝트에서 가장 많이 사용하는 패턴
- 코드 규모가 커져도 확장하기 편함

### 후속 질문 1
위 설명을 참고하여 백엔드 프로젝트 구조를 선택해 주세요.

A) 기능별 분리 (AI 추천)
B) 레이어별 분리
C) 혼합 방식
D) 기타 (아래 [Answer]: 태그 뒤에 설명해 주세요)

[Answer]: A

---

## 2. ORM 설명

### ORM이란?
ORM(Object-Relational Mapping)은 **코드로 데이터베이스를 다룰 수 있게 해주는 도구**입니다.

SQL을 직접 쓰는 대신:
```sql
SELECT * FROM menu_items WHERE category_id = 1;
```

Python 코드로 작성:
```python
items = MenuItem.query.filter(MenuItem.category_id == 1).all()
```

DB 테이블도 코드로 정의합니다:
```python
class MenuItem:
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    price = Column(Integer, nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"))
```

### 각 보기 비교

#### A) SQLAlchemy
- **한마디**: Python에서 가장 오래되고 널리 쓰이는 ORM
- **장점**: 자료가 많음, 안정적, 기능이 풍부
- **단점**: 학습 곡선이 있음, FastAPI와 함께 쓸 때 비동기 설정이 좀 번거로움
- **코드 예시**:
```python
class MenuItem(Base):
    __tablename__ = "menu_items"
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    price = Column(Integer, nullable=False)
```

#### B) Tortoise ORM
- **한마디**: 비동기(async) 전용 ORM, Django ORM과 문법이 비슷
- **장점**: FastAPI의 비동기와 자연스럽게 연동, 문법이 직관적
- **단점**: SQLAlchemy에 비해 자료가 적음, 커뮤니티가 상대적으로 작음
- **코드 예시**:
```python
class MenuItem(Model):
    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=100)
    price = fields.IntField()
```

#### C) SQLModel (AI 추천)
- **한마디**: FastAPI 제작자(tiangolo)가 만든 라이브러리. SQLAlchemy + Pydantic 합침
- **장점**: FastAPI와 궁합이 최고, DB 모델과 API 스키마를 하나로 정의, 코드가 제일 간결
- **단점**: 비교적 신생 프로젝트, 복잡한 쿼리는 SQLAlchemy 문법 필요
- **코드 예시**:
```python
class MenuItem(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    price: int
```

### AI 추천
**C) SQLModel을 추천합니다.**
- FastAPI와 같은 제작자가 만들어서 통합이 매끄러움
- DB 모델 정의와 API 요청/응답 스키마를 하나의 클래스로 관리 가능
- 코드가 가장 간결하고 읽기 쉬움
- 내부적으로 SQLAlchemy를 사용하므로 필요 시 SQLAlchemy 기능도 활용 가능

### 후속 질문 2
위 설명을 참고하여 ORM을 선택해 주세요.

A) SQLAlchemy
B) Tortoise ORM
C) SQLModel (AI 추천)
D) 기타 (아래 [Answer]: 태그 뒤에 설명해 주세요)

[Answer]: CS

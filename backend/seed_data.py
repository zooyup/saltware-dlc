"""호프집 샘플 메뉴 데이터 시드 스크립트"""
import requests

BASE = "http://localhost:8000/api/v1"

# 1. 슈퍼 관리자 로그인
res = requests.post(f"{BASE}/auth/super-admin/login", json={
    "username": "superadmin", "password": "admin1234"
})
sa_token = res.json()["access_token"]
sa_headers = {"Authorization": f"Bearer {sa_token}"}

# 2. 매장 생성
res = requests.post(f"{BASE}/stores", json={
    "store_code": "hophouse",
    "admin_username": "admin",
    "admin_password": "1234"
}, headers=sa_headers)
print(f"매장 생성: {res.json()}")

# 3. 매장 관리자 로그인
res = requests.post(f"{BASE}/auth/admin/login", json={
    "store_code": "hophouse",
    "username": "admin",
    "password": "1234"
})
admin_token = res.json()["access_token"]
admin_headers = {"Authorization": f"Bearer {admin_token}"}

# 4. 카테고리 생성
categories = [
    {"name": "맥주", "display_order": 0},
    {"name": "치킨", "display_order": 1},
    {"name": "안주", "display_order": 2},
    {"name": "식사", "display_order": 3},
    {"name": "음료", "display_order": 4},
]

cat_ids = {}
for cat in categories:
    res = requests.post(f"{BASE}/menus/categories", json=cat, headers=admin_headers)
    data = res.json()
    cat_ids[cat["name"]] = data["id"]
    print(f"카테고리: {data}")

# 5. 메뉴 항목 생성
menu_items = [
    # 맥주
    {
        "category_id": cat_ids["맥주"], "name": "카스 생맥주 500ml",
        "price": 5000, "description": "시원한 국산 생맥주",
        "image_url": "https://picsum.photos/seed/beer1/200/200",
        "display_order": 0,
    },
    {
        "category_id": cat_ids["맥주"], "name": "하이네켄 500ml",
        "price": 7000, "description": "네덜란드 프리미엄 라거",
        "image_url": "https://picsum.photos/seed/beer2/200/200",
        "display_order": 1,
    },
    # 치킨
    {
        "category_id": cat_ids["치킨"], "name": "후라이드 치킨",
        "price": 18000, "description": "바삭한 오리지널 후라이드",
        "image_url": "https://picsum.photos/seed/chicken1/200/200",
        "display_order": 0,
    },
    {
        "category_id": cat_ids["치킨"], "name": "양념 치킨",
        "price": 19000, "description": "달콤 매콤한 양념 치킨",
        "image_url": "https://picsum.photos/seed/chicken2/200/200",
        "display_order": 1,
    },
    {
        "category_id": cat_ids["치킨"], "name": "간장 치킨",
        "price": 19000, "description": "짭쪼름한 간장 소스 치킨",
        "image_url": "https://picsum.photos/seed/chicken3/200/200",
        "display_order": 2,
    },
    # 안주
    {
        "category_id": cat_ids["안주"], "name": "감자튀김",
        "price": 8000, "description": "바삭한 감자튀김 + 케첩",
        "image_url": "https://picsum.photos/seed/fries1/200/200",
        "display_order": 0,
    },
    {
        "category_id": cat_ids["안주"], "name": "소시지 모듬",
        "price": 12000, "description": "비엔나+프랑크+킬바사 모듬",
        "image_url": "https://picsum.photos/seed/sausage1/200/200",
        "display_order": 1,
    },
    {
        "category_id": cat_ids["안주"], "name": "마른안주 세트",
        "price": 10000, "description": "오징어채, 땅콩, 어포",
        "image_url": "https://picsum.photos/seed/snack1/200/200",
        "display_order": 2,
    },
    # 식사
    {
        "category_id": cat_ids["식사"], "name": "볶음밥",
        "price": 8000, "description": "김치 볶음밥 + 계란후라이",
        "image_url": "https://picsum.photos/seed/rice1/200/200",
        "display_order": 0,
    },
    # 음료
    {
        "category_id": cat_ids["음료"], "name": "콜라 500ml",
        "price": 3000, "description": "코카콜라",
        "image_url": "https://picsum.photos/seed/cola1/200/200",
        "display_order": 0,
    },
    {
        "category_id": cat_ids["음료"], "name": "사이다 500ml",
        "price": 3000, "description": "칠성사이다",
        "image_url": "https://picsum.photos/seed/soda1/200/200",
        "display_order": 1,
    },
]

for item in menu_items:
    res = requests.post(f"{BASE}/menus/items", json=item, headers=admin_headers)
    data = res.json()
    print(f"메뉴: {data.get('name', data)}")

# 6. 테이블 생성 (5개)
for i in range(1, 6):
    res = requests.post(f"{BASE}/tables", json={
        "table_number": i, "password": "1234"
    }, headers=admin_headers)
    print(f"테이블 {i}: {res.json()}")

print("\n=== 시드 데이터 완료 ===")
print("매장 코드: hophouse")
print("관리자: admin / 1234")
print("테이블 1~5: 비밀번호 1234")

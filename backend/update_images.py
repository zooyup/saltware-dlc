"""메뉴 이미지를 로컬 SVG로 업데이트"""
import requests

BASE = "http://localhost:8000/api/v1"

res = requests.post(f"{BASE}/auth/admin/login", json={
    "store_code": "hophouse", "username": "admin", "password": "1234"
})
token = res.json()["access_token"]
headers = {"Authorization": f"Bearer {token}"}

image_map = {
    "카스 생맥주 500ml": "/static/menu-images/cass-beer.svg",
    "하이네켄 500ml": "/static/menu-images/heineken.svg",
    "후라이드 치킨": "/static/menu-images/fried-chicken.svg",
    "양념 치킨": "/static/menu-images/yangnyeom-chicken.svg",
    "간장 치킨": "/static/menu-images/ganjang-chicken.svg",
    "감자튀김": "/static/menu-images/french-fries.svg",
    "소시지 모듬": "/static/menu-images/sausage.svg",
    "마른안주 세트": "/static/menu-images/dried-snack.svg",
    "볶음밥": "/static/menu-images/fried-rice.svg",
    "콜라 500ml": "/static/menu-images/cola.svg",
    "사이다 500ml": "/static/menu-images/cider.svg",
}

res = requests.get(f"{BASE}/menus/items", headers=headers)
items = res.json()

for item in items:
    if item["name"] in image_map:
        res = requests.put(f"{BASE}/menus/items/{item['id']}", json={
            "image_url": image_map[item["name"]]
        }, headers=headers)
        print(f"{item['name']}: {res.status_code}")

print("Done!")

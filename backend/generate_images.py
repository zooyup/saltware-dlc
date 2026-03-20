"""각 메뉴에 맞는 SVG 이미지 생성"""
import os

IMAGE_DIR = "static/menu-images"

# 메뉴별 이모지 + 배경색
menu_images = {
    "cass-beer": {"emoji": "🍺", "bg": "#1a1a2e", "label": "카스 생맥주"},
    "heineken": {"emoji": "🍻", "bg": "#006400", "label": "하이네켄"},
    "fried-chicken": {"emoji": "🍗", "bg": "#8B4513", "label": "후라이드"},
    "yangnyeom-chicken": {"emoji": "🍗", "bg": "#CC3333", "label": "양념치킨"},
    "ganjang-chicken": {"emoji": "🍗", "bg": "#654321", "label": "간장치킨"},
    "french-fries": {"emoji": "🍟", "bg": "#DAA520", "label": "감자튀김"},
    "sausage": {"emoji": "🌭", "bg": "#8B0000", "label": "소시지"},
    "dried-snack": {"emoji": "🦑", "bg": "#2F4F4F", "label": "마른안주"},
    "fried-rice": {"emoji": "🍳", "bg": "#FF8C00", "label": "볶음밥"},
    "cola": {"emoji": "🥤", "bg": "#8B0000", "label": "콜라"},
    "cider": {"emoji": "🥤", "bg": "#228B22", "label": "사이다"},
}

svg_template = """<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="0 0 200 200">
  <rect width="200" height="200" rx="16" fill="{bg}"/>
  <text x="100" y="95" text-anchor="middle" font-size="72">{emoji}</text>
  <text x="100" y="150" text-anchor="middle" font-size="18" fill="white" font-family="sans-serif" font-weight="bold">{label}</text>
</svg>"""

for name, data in menu_images.items():
    svg = svg_template.format(**data)
    path = os.path.join(IMAGE_DIR, f"{name}.svg")
    with open(path, "w") as f:
        f.write(svg)
    print(f"Created: {path}")

print(f"\nTotal: {len(menu_images)} images")

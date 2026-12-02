import json
from danh_muc import category_report

def convert_category(data):
    items = []
    for item in data.get("items", []):
        items.append(convert_category(item) if isinstance(item, dict) else item)
    return (data["name"], items)

def main():
    json_text = """{
      "name": "Tháng 7",
      "items": [
        {"name": "Ăn uống", "items": [
          {"name": "Ăn sáng", "items": [30000, 25000]}, 120000
        ]},
        {"name": "Di chuyển", "items": [
          {"name": "Gửi xe", "items": [10000, 10000]}, 80000
        ]},
        {"name": "Hoàn tiền", "items": [-20000]}
      ]
    }"""
    data = json.loads(json_text)
    category = convert_category(data)
    print(category_report(category))
    print("\nJSON đã tuần tự hóa:")
    print(json.dumps(data, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()

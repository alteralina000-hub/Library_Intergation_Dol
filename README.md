python -c '
with open("data_service.py", "r", encoding="utf-8") as f:
    text = f.read()
target = "def add_new_project(title, lead, budget):\n"
check = target + "    if not title or not str(title).strip():\n        raise ValueError(\"Название проекта не может быть пустым!\")\n    if not lead or not str(lead).strip():\n        raise ValueError(\"Руководитель проекта не может быть пустым!\")\n"
if target in text and "не может быть пустым" not in text:
    with open("data_service.py", "w", encoding="utf-8") as f:
        f.write(text.replace(target, check, 1))
' && python -m unittest -v test_e2e.py

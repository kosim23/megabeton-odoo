import re
import argostranslate.package
import argostranslate.translate

# 1. Ingliz -> Rus offline til paketini bir marta yuklab o'rnatish
print("Offline til modeli tekshirilmoqda...")
argostranslate.package.update_package_index()
available_packages = argostranslate.package.get_available_packages()
pkg = next(
    p for p in available_packages
    if p.from_code == "en" and p.to_code == "ru"
)
argostranslate.package.install_from_path(pkg.download())
print("Til modeli tayyor! Tarjima boshlandi...")

# 2. ru.po faylini o'qish va tarjima qilish
with open('ru.po', 'r', encoding='utf-8') as f:
    content = f.read()

pattern = re.compile(r'(msgid "([^"]+)"\nmsgstr "")')
matches = pattern.findall(content)

valid_items = [(full, text) for full, text in matches if len(text.strip()) > 1]
total = len(valid_items)
print(f"Jami tarjima qilinadigan satrlar: {total}")

for idx, (full_block, en_text) in enumerate(valid_items, 1):
    ru_text = argostranslate.translate.translate(en_text, "en", "ru")
    # Texnik belgilarni (%s, %d, qo'shtirnoq) saqlab qolish
    ru_text = ru_text.replace('"', '\\"').replace('% s', '%s').replace('% d', '%d')
    new_block = f'msgid "{en_text}"\nmsgstr "{ru_text}"'
    content = content.replace(full_block, new_block, 1)

    if idx % 250 == 0 or idx == total:
        print(f"Tayyor: {idx} / {total}")

with open('ru_translated.po', 'w', encoding='utf-8') as f:
    f.write(content)

print("Muvaffaqiyatli yakunlandi! ru_translated.po fayli tayyor.")

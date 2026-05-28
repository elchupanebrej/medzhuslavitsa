# Ukrainian to Medzuslavica Transliterator

Python скрипт для перекладу української мови в алфавіт Меджуславица з використанням ICU (International Components for Unicode).

## Встановлення

1. Встановіть залежності:
```bash
pip install -r requirements.txt
```

2. Для Windows користувачів може знадобитися встановити ICU бібліотеки:
```bash
pip install PyICU
```

## Використання

### Базове використання

```python
from src.interslavic.ascii_unicode_medzuslavica import UkrainianToMedzuslavica

transliterator = UkrainianToMedzuslavica()

# Переклад окремого слова
word = "яблуко"
result = transliterator.transliterate(word)
print(result)  # a̹bluko

# Переклад речення
sentence = "Україна — це країна в Європі."
result = transliterator.transliterate(sentence)
print(result)  # Ukra̹ına — ce kra̹ına v E̹vropı̹.
```

### Переклад файлу

```python
# Переклад файлу з збереженням результату
transliterator.transliterate_file("input.txt", "output.txt")

# Переклад файлу без збереження
result = transliterator.transliterate_file("input.txt")
print(result)
```

### Запуск демонстрації

```bash
python ascii_unicode_medzhuslavica.py
```

## Правила перекладу

Скрипт реалізує наступні правила з алфавіту Меджуславица:

1. **Йотовані голосні**: `я` → `a̹`, `є` → `e̹`, `ї` → `ı̹`, `ю` → `u̹`
2. **М'які приголосні**: `пь` → `ṕ`, `дь` → `d́`, тощо
3. **Апостроф**: `п'ять` → `ṕa̹t́`
4. **Базові звуки**: `а` → `a`, `е` → `e`, `и/і` → `ı`, тощо

## Приклади

| Українське | Меджуславица |
|------------|--------------|
| яблуко     | a̹bluko      |
| єдність    | e̹dńıst́     |
| їжак       | ı̹žak        |
| юнак       | u̹nak        |
| п'ять      | ṕa̹t́        |
| місто      | mı̹sto       |
| Україна    | Ukra̹ına     |

## Технічні деталі

- Використовує ICU для нормалізації Unicode
- Підтримує всі українські літери та диграфи
- Правильно обробляє м'який знак та апостроф
- Зберігає пунктуацію та пробіли
- Підтримує UTF-8 кодування

## Ліцензія

Цей проект розроблено для дослідницьких цілей згідно з принципами алфавіту Меджуславица. 
# file_organizer

Лабораторна робота 5. Варіант 3 — організатор файлів із пошуком дублікатів.

## Запуск

```bash
python -m file_organizer scan --source tests_data/tiny
python -m file_organizer duplicates --source tests_data/tiny
python -m file_organizer organize --source tests_data/tiny --target output/organized --dry-run
python -m pytest
```

## Структура пакета

- `scanner.py` — рекурсивний обхід, метадані у DataFrame
- `hashing.py` — sha256 шматками
- `duplicates.py` — групування за розміром і хешем
- `mover.py` — переміщення з обробкою колізій
- `reports/` — CSV та JSON-звіти
- `__main__.py` — CLI через argparse

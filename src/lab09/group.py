import csv
from pathlib import Path
from src.lab04.io_txt_csv import ensure_parent_dir
from src.lab08.models import (
    STUDENT_FIELDS,
    student_from_dict,
    student_to_dict,
    make_student,
    validate_student,
)


def ensure_storage(path: str | Path) -> None:
    """Создаёт файл хранилища и каталоги при необходимости, записывая заголовок."""
    file_path = Path(path)
    if not file_path.exists():
        ensure_parent_dir(file_path)
        with file_path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(STUDENT_FIELDS)


def load_students(path: str | Path) -> list[dict]:
    """Читает записи из CSV, проверяет заголовок и валидирует каждую строку."""
    file_path = Path(path)
    with file_path.open("r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        if reader.fieldnames is None:
            raise ValueError("В CSV-файле отсутствует строка-заголовок")

        if list(reader.fieldnames) != list(STUDENT_FIELDS):
            raise ValueError(
                f"Неверный заголовок CSV: ожидалось {list(STUDENT_FIELDS)}, получено {list(reader.fieldnames)}"
            )

        students: list[dict] = []
        for idx, row in enumerate(reader, start=1):
            line_num = idx + 1

            if None in row:
                raise ValueError(f"Строка {line_num}: лишние столбцы в CSV")

            if any(value is None for value in row.values()):
                raise ValueError(f"Строка {line_num}: в строке CSV не хватает значений столбцов")

            row_data = dict(row)
            raw_gpa = row_data.get("gpa")
            if raw_gpa is not None and str(raw_gpa).strip() != "":
                try:
                    row_data["gpa"] = float(raw_gpa)
                except ValueError:
                    pass

            try:
                students.append(student_from_dict(row_data))
            except ValueError as e:
                raise ValueError(f"Строка {line_num}: {e}") from e

    return students

def save_students(path: str | Path, students: list[dict]) -> None:
    """Перезаписывает CSV-файл заголовком и валидированными записями."""
    file_path = Path(path)
    ensure_parent_dir(file_path)

    validated_rows = [student_to_dict(rec) for rec in students]

    with file_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=STUDENT_FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(validated_rows)


def add_student(path: str | Path, student: dict) -> None:
    """Валидирует запись студента и добавляет её в хранилище."""
    validate_student(student)
    ensure_storage(path)

    students = load_students(path)
    students.append(student_to_dict(student))
    save_students(path, students)


def list_students(path: str | Path, sort_by: str | None = None) -> list[dict]:
    """Возвращает список студентов с необязательной сортировкой по 'fio' или 'gpa'."""
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError(f"Неизвестный ключ сортировки: {sort_by!r}")

    students = load_students(path)

    if sort_by == "fio":
        return sorted(students, key=lambda s: s["fio"].casefold())
    if sort_by == "gpa":
        return sorted(students, key=lambda s: s["gpa"])
    return students


def find_students(path: str | Path, substr: str) -> list[dict]:
    """Ищет студентов по подстроке в ФИО без учёта регистра."""
    query = substr.casefold()
    students = load_students(path)
    return [s for s in students if query in s["fio"].casefold()]


def remove_student(path: str | Path, fio: str) -> int:
    """Удаляет все записи с указанным ФИО и возвращает число удалённых записей."""
    students = load_students(path)
    remaining = [s for s in students if s["fio"] != fio]
    removed_count = len(students) - len(remaining)

    if removed_count > 0:
        save_students(path, remaining)

    return removed_count


def update_student(path: str | Path, fio: str, **fields) -> bool:
    """Обновляет поля первой найденной записи по ФИО с проверкой полей и валидацией."""
    for key in fields:
        if key not in STUDENT_FIELDS:
            raise KeyError(f"Неизвестное поле записи: {key!r}")

    students = load_students(path)

    for idx, rec in enumerate(students):
        if rec["fio"] == fio:
            merged = {**rec, **fields}
            updated_rec = make_student(
                fio=merged["fio"],
                birthdate=merged["birthdate"],
                group=merged["group"],
                gpa=merged["gpa"],
            )
            students[idx] = updated_rec
            save_students(path, students)
            return True

    return False
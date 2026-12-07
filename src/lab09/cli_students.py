import argparse
import sys
from src.lab08.models import format_student, make_student
from src.lab09.group import (
    add_student,
    find_students,
    list_students,
    remove_student,
    update_student,
)


def build_parser() -> argparse.ArgumentParser:
    """Создаёт и настраивает парсер аргументов командной строки для ЛР9."""
    parser = argparse.ArgumentParser(
        description="CLI-утилита для работы с CSV-хранилищем студентов"
    )
    parser.add_argument(
        "--db",
        default="data/lab09/students.csv",
        help="Путь к CSV-файлу хранилища (по умолчанию: data/lab09/students.csv)",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # Подкоманда add
    p_add = subparsers.add_parser("add", help="Добавить запись студента")
    p_add.add_argument("--fio", required=True, help="ФИО студента")
    p_add.add_argument("--birthdate", required=True, help="Дата рождения (YYYY-MM-DD)")
    p_add.add_argument("--group", required=True, help="Учебная группа")
    p_add.add_argument("--gpa", required=True, type=float, help="Средний балл (0..5)")

    # Подкоманда list
    p_list = subparsers.add_parser("list", help="Вывести список студентов")
    p_list.add_argument(
        "--sort",
        choices=["fio", "gpa"],
        default=None,
        help="Поле сортировки: fio или gpa",
    )

    # Подкоманда find
    p_find = subparsers.add_parser("find", help="Найти студентов по подстроке в ФИО")
    p_find.add_argument("--q", required=True, help="Подстрока для поиска")

    # Подкоманда remove
    p_remove = subparsers.add_parser("remove", help="Удалить записи по ФИО")
    p_remove.add_argument("--fio", required=True, help="ФИО студента для удаления")

    # Подкоманда update
    p_update = subparsers.add_parser("update", help="Обновить поля записи студента")
    p_update.add_argument("--fio", required=True, help="ФИО студента для поиска")
    p_update.add_argument("--gpa", type=float, default=None, help="Новый GPA")
    p_update.add_argument("--group", default=None, help="Новая группа")
    p_update.add_argument("--birthdate", default=None, help="Новая дата рождения")

    return parser


def main() -> None:
    """Точка входа CLI: разбирает аргументы, вызывает CRUD-функции и обрабатывает ошибки."""
    parser = build_parser()
    args = parser.parse_args()

    try:
        if args.command == "add":
            student = make_student(args.fio, args.birthdate, args.group, args.gpa)
            add_student(args.db, student)
            print(f"Добавлено: {format_student(student)}")

        elif args.command == "list":
            students = list_students(args.db, sort_by=args.sort)
            if not students:
                print("Список студентов пуст.")
            else:
                for rec in students:
                    print(format_student(rec))

        elif args.command == "find":
            found = find_students(args.db, args.q)
            if not found:
                print("Студенты не найдены.")
            else:
                for rec in found:
                    print(format_student(rec))

        elif args.command == "remove":
            removed = remove_student(args.db, args.fio)
            print(f"Удалено записей: {removed}")

        elif args.command == "update":
            fields = {}
            if args.gpa is not None:
                fields["gpa"] = args.gpa
            if args.group is not None:
                fields["group"] = args.group
            if args.birthdate is not None:
                fields["birthdate"] = args.birthdate

            if not fields:
                raise ValueError("Укажите хотя бы одно поле для обновления (--gpa, --group, --birthdate)")

            updated = update_student(args.db, args.fio, **fields)
            if updated:
                print(f"Запись '{args.fio}' обновлена.")
            else:
                print(f"Студент '{args.fio}' не найден.")

    except (ValueError, KeyError, FileNotFoundError) as exc:
        print(f"Ошибка: {exc}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
# Лабораторная работа №9

## Реализованные компоненты
* `src/lab09/group.py` — служебные функции (`ensure_storage`, `load_students`, `save_students`) и CRUD-функции (`add_student`, `list_students`, `find_students`, `remove_student`, `update_student`), работающие по схеме «загрузить → изменить → сохранить» с передачей пути к файлу первым аргументом.
* `src/lab09/cli_students.py` — CLI с общим флагом `--db` и подкомандами `add`, `list`, `find`, `remove`, `update`; вывод записей через `format_student`, ошибки валидации — в `stderr` с кодом возврата `1`.
* `src/lab09/__init__.py` — инициализация пакета.
* `data/lab09/students.csv` — CSV-хранилище студентов с заголовком `fio,birthdate,group,gpa`.
* `images/lab09/` — скриншоты работы команд и обработки ошибок.

## Исходный students.csv:

```text
fio,birthdate,group,gpa
Клод Клодович,2007-10-10,БИВТ-26-6-1,4.3
Белков Алексей Константинович,2006-12-03,БИВТ-26-6-2,2.7
Находова Анна Сергеевна,2007-04-22,БИВТ-26-6-1,4.85
```

## Сценарий работы (6 команд)

1. Добавление студента (add)

```text
python -m src.lab09.cli_students add --fio "Новикова Дарья Олеговна" --birthdate "2009-07-10" --group "БИВТ-26-6-1" --gpa 3.3
```
![im1](../../images/lab09/im1.png)

### 2. Вывод списка без сортировки (list)

```text
python -m src.lab09.cli_students list

```

![im2](../../images/lab09/im2.png)

### 3. Вывод списка с сортировкой по gpa (list --sort gpa)

```text
python -m src.lab09.cli_students list --sort gpa
```

![im3](../../images/lab09/im3.png)

### 4. Поиск по подстроке в ФИО (find --q ...)

```text
python -m src.lab09.cli_students find --q "клод"
```

![im4](../../images/lab09/im4.png)

### 5. Обновление записи (update) и удаление (remove)

```text
python -m src.lab09.cli_students update --fio "Белков Алексей Константинович" --gpa 5.0
python -m src.lab09.cli_students remove --fio "Находова Анна Сергеевна"
```

![im5](../../images/lab09/im5.png)

![im6](../../images/lab09/im6.png)

### Проверка ошибки валидации при неверном gpa

```text
python -m src.lab09.cli_students add --fio "Тест Ошибок" --birthdate "2007-01-01" --group "БИВТ-26-6-1" --gpa 6.5
```

![im7](../../images/lab09/im7.png)

## Итоговый students.csv:

```text
fio,birthdate,group,gpa
Клод Клодович,2007-10-10,БИВТ-26-6-1,4.3
Белков Алексей Константинович,2006-12-03,БИВТ-26-6-2,5.0
Новикова Дарья Олеговна,2009-07-10,БИВТ-26-6-1,3.3
```

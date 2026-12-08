"""Проверка выходного файла до записи."""

def check_output(source, target):
    if target.exists() and source.samefile(target):
        raise ValueError("Для результата нужен отдельный файл")

from rich import print as rprint # импортируем функцию из библиотеки под другим именем что-бы не перепутать с базовым print
from rich.console import Console
from rich.table import Table # импортируем функцию для создания таблиц (требуется функция Console)
from rich.markdown import Markdown as md # импортируем функцию для вывода в формате Markdown (требуется функция Console)
from rich.progress import track as t
import time

rprint("[bold red]Это красный жирный текст[/bold red]: А это белый текст.")
rprint("[green]Успех[/green]: Данные сохранены.")

console = Console() # сохраняем все прелести функции Console в отдельную переменную

table = Table(title="Тестовая таблица") # создаем таблицу с названием

table.add_column("ID", justify="right", style="cyan", no_wrap=True) # создаем столбик таблицы под названием ID, выравнением направо, сокращением излишнего текста как ... и циановым(голубым) текстом
table.add_column("Задача", style="magenta") # создаем столбик таблицы под названием Задача, выравнением налево и пурпурным текстом
table.add_column("Статус", justify="center", style="green") # создаем столбик таблицы под названием Статус, выравнением в центр и зеленым текстом

table.add_row("1", "Действие 1", "✅") # создаем строку таблицы с 3(должно соответствовать кол-ву столбиков) полями для текста
table.add_row("2", "Действие 2", "⏳") # создаем еще одну строку таблицы

console.print(table) # выводим нашу таблицу в консоль

for i in t(range(100), description="Представим что мы что-то делаем..."): # создаем шкалу прогресса с надписью
    time.sleep(0.05)  # время между каждым процентом прогресса

markdown = md("# Markdown заголовок\nЭто **жирный текст**, а это `код`.") # пишет заголовок в центр делает перенос сттроки и выводит остальной текст
console.print(markdown) # выводим наш markdown в консоль
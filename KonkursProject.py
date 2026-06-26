#Подключение модулей
import os
import random
import time
import sys
import turtle

#Класс Портфолио, он создает вокруг себя систему, которая управляет данными и файлами. Выбор цифры, открывает конкретный файл.
class Portfolio:
    def __init__(self):
        base_dir = os.path.dirname(__file__)
        self.userAnswer = None #Создание переменной для выбора пользователя в меню программы.
        self.logo_shown = False #Пометка, что логотип ещё не создан.
        
        #Разделы с информацией
        self.modules = {
            "1": ("О себе", os.path.join(base_dir, "ModuleNumber1.txt")),
            "2": ("Моя цель", os.path.join(base_dir, "ModuleNumber2.txt")),
            "3": ("Как я пришёл в IT", os.path.join(base_dir, "ModuleNumber3.txt")),
            "4": ("Мой ментор", os.path.join(base_dir, "ModuleNumber4.txt")),
            "5": ("Точка А → Точка Б", os.path.join(base_dir, "ModuleNumber5.txt")),
            "6": ("Хобби и интересы", os.path.join(base_dir, "ModuleNumber6.txt")),
            "7": ("Мои лучшие работы", os.path.join(base_dir, "ModuleNumber7.txt")),
            "8": ("Ссылка на GitHub", os.path.join(base_dir, "ModuleNumber8.txt"))
        }
        
    #Анимация текста
    def type_text(self, text, delay=0.01):
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()
    
    #Функция очистки экрана
    def clear(self):
        os.system('cls' if os.name == 'nt' else 'clear')
    
    #Рисовка лого
    def draw_logo(self):
        if self.logo_shown:
            print("Чтобы напечатать логотип снова, вам нужно перезапустить программу!")
            return

        self.logo_shown = True  #Пометка того, что логотип уже был отрисован. Это блокирует запуск ошибки, которая возникает при попытке второй раз нарисовать логотип
        
        #Создание и настройка экрана для рисовки
        screen = turtle.Screen()
        screen.setup(900, 600)
        screen.bgcolor("#04044D")
        
        #Настройка кисти
        t = turtle.Turtle()
        t.hideturtle()
        t.speed(0)
        t.color("white")
        t.pensize(2)

        #Создание фигур для отрисовки логотипа
        def parallelogram(x, y, w, h, shift):
            t.up()
            t.goto(x, y)
            t.down()
            t.begin_fill()

            t.goto(x + shift, y + h)
            t.goto(x + shift + w, y + h)
            t.goto(x + w, y)
            t.goto(x, y)

            t.end_fill()

        parallelogram(-260, 30, 170, 90, 75) #Вверхняя фигура
        parallelogram(-260, 10, 170, -90, 75) #Нижняя фигура
        
        #Отрисовка верхней надписи
        t.up()
        t.goto(0, -25)
        t.write("cap", font=("Arial", 100, "bold"))
        
        #Отрисовка нижней надписи
        t.goto(10, -25)
        t.write("EDUCATION", font=("Arial", 18, "bold"))
        
        turtle.done() #Завершение работы с рисовкой.
        
    #Функция открытия и просмотра текстовых файлов
    def showModule(self, userAnswer):
        if userAnswer in self.modules:
            title, filePath = self.modules[userAnswer]
            try: #Обработка ошибок
                self.clear()
                with open(filePath, "r", encoding="utf-8") as file:
                    content = file.read()
                     
                print("=" * len(title))
                print(title.upper())
                print("=" * len(title))
                
                self.type_text(content)
                
                print("—" * 150)
            
            #Что выйдет в случае, если не найдется файл.       
            except FileNotFoundError: 
                print("Файл не найден")
        
    #Функция меню
    def mainMenu(self):
        print(f"{"=" * 50} \n Привет! Выбери нужный тебе раздел: \n{"=" * 50} \n   1 — О мне \n   2 — Моя цель \n   3 — Как я пришёл в IT \n   4 — Мой ментор \n   5 — Точка А -> Точка Б \n   6 — Мои хобби и интересы \n   7 — Мои лучшие работы \n   8 — Ссылка на GitHub \n   9 — Посмотреть логотип \n   10 — Посмотреть случайный раздел  \n   0 — Выход \n{"=" * 50}")
        while True: #Цикл меню, который даёт доступ к постоянному выбору операций.
            self.userAnswer = input(" Выберите🧠:")
            
            #Открывает файлы. Каждый файл — 1 раздел
            if self.userAnswer in self.modules:
                self.showModule(self.userAnswer)
    
            #Рисует логотип
            elif self.userAnswer == "9":
                self.draw_logo()  
            
            #Случайный выбор текста для чтения
            elif self.userAnswer == "10":
                randomModuleChoice = random.choice(list(self.modules.keys()))
                self.showModule(randomModuleChoice)
            
            #Выход
            elif self.userAnswer == "0": 
                print("До свидания!👋")
                break
            
            #Обработка неправильно ввода/ошибок
            else:
                print("Неверный ввод❌! Попробуй ещё.")
                continue

portfolio = Portfolio() #Создание объекта в классе
portfolio.mainMenu() #Запуск меню программы


import json
import random
from .print_result import print_result
from .cm_timer import cm_timer_1

@print_result
def f1(arg):
    return sorted(list(set(arg)), key=lambda x: (-len(x), x))

@print_result
def f2(arg):
    return list(filter(lambda x: x.lower().startswith(("программист", "разработчик")), arg))

@print_result
def f3(arg):
    return list(map(lambda x: x + " с опытом работы с Python", arg))

@print_result
def f4(arg):
    random.seed(42)
    if not arg:
        return arg
    n = random.randint(50000, 150000)
    arg[-1] = arg[-1] + f" Средняя зарплата: {n} руб."
    return arg

if __name__ == '__main__':
    path = 'lab_python_fp/data_light.json' 
    
    try:
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        job_titles = []
        for item in data:
            if isinstance(item, dict):
                title = item.get('job-name') 
                if title:
                    job_titles.append(title)
        
        print(f"Загружено вакансий: {len(job_titles)}")
        
        with cm_timer_1():
            f4(f3(f2(f1(job_titles))))
            
    except FileNotFoundError:
        print(f"Ошибка: Файл {path} не найден.")
    except Exception as e:
        print(f"Произошла ошибка при чтении файла: {e}")
def field(items, *args):
   
    assert len(args) > 0, "Необходимо передать хотя бы один ключ"
    if len(args) == 1:
        for item in items:
            val = item.get(args[0])
            if val is not None:
                yield val
    else:
        for item in items:
            res = {key: item.get(key) for key in args if item.get(key) is not None}
            if res:
                yield res
if __name__ == '__main__':
    figures = [
        {'name': 'Куб', 'side': 2, 'color': 'red'},
        {'name': 'Конус', 'radius': 3, 'height': 4},
        {'name': 'Тетраэдр', 'edge': 5, 'color': 'blue'},
        {'name': 'Куб', 'side': None, 'color': 'green'}
    ]
    print("--- 1. Запрос одного поля ('name') ---")
    for val in field(figures, 'name'):
        print(val)
    print("\n--- 2. Запрос двух полей ('name', 'side') ---")
    for d in field(figures, 'name', 'side'):
        print(d)
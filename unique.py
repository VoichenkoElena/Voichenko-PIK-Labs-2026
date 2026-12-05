class Unique(object):
    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.ignore_case = kwargs.get('ignore_case', False)
        self.limit = kwargs.get('limit', None)
        self.seen = set()
        self.count = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.limit is not None and self.count >= self.limit:
            raise StopIteration
        while True:
            item = next(self.items)
            check_item = item
            if isinstance(item, str) and self.ignore_case:
                check_item = item.lower()
            if check_item not in self.seen:
                self.seen.add(check_item)
                self.count += 1
                return item

if __name__ == '__main__':
    print("--- Введите данные через пробел ---")
    user_input = input("Данные: ") 
    
    data = user_input.split() 
    
    print("\n--- 1. Уникальные с лимитом N ---")
    limit_input = input("Введите лимит N (или нажмите Enter, чтобы без лимита): ")
    limit = int(limit_input) if limit_input.strip() else None
    
    print(f"Результат (лимит={limit}):")
    print(list(Unique(data, limit=limit)))
    
    print("\n--- 2. Игнорировать регистр? ---")
    ignore = input("Введите 'да' или 'нет': ").lower() == 'да'
    print(f"Результат (ignore_case={ignore}):")
    print(list(Unique(data, ignore_case=ignore)))
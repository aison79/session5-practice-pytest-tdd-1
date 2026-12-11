def find_duplicates(lst):
    seen = set()
    duplicates = set()

    for item in lst:
        if item in seen:
            duplicates.add(item)
        seen.add(item)

    return list(duplicates)

def difference_set(a, b):
    result = set()
    for item in a:
        if item not in b:
            result.add(item)
    return result

def square_tuple(t):
    squares = []
    for number in t:
        squares.append(number ** 2)
    return tuple(squares)

def merge_dicts(a, b):
    result = a.copy()

    for key, value in b.items():
        result[key] = result.get(key, 0) + value

    return result

class ToDo:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def remove_task(self, task):
        if task in self.tasks:
            self.tasks.remove(task)

    def list_tasks(self):
        return self.tasks.copy()

def flatten_list_once(lst):
    result = []

    for item in lst:
        if isinstance(item, list):
            result.extend(item)
        else:
            result.append(item)

    return result
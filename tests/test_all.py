from python_exercises import ToDo, difference_set, find_duplicates, merge_dicts, square_tuple, flatten_list_once


def test_find_duplicates():
    result = find_duplicates([1, 2, 2, 3, 4, 4, 5])
    assert sorted(result) == [2, 4]

def test_difference_set():
        assert difference_set({1, 2, 3}, {2, 3, 4}) == {1}

def test_square_tuple():
    assert square_tuple((-2, 0, 3)) == (4, 0, 9)

def test_merge_dicts():
    result = merge_dicts({"a": 2, "b": 3}, {"b": 4, "c": 5})
    assert result == {"a": 2, "b": 7, "c": 5}

def test_todo_class():
    todo = ToDo()
    todo.add_task("task1")
    todo.add_task("task2")
    assert todo.list_tasks() == ["task1", "task2"]

    todo.remove_task("task1")
    assert todo.list_tasks() == ["task2"]

def test_flatten_list_once():
    assert flatten_list_once([[1, 2], [3, 4], 5]) == [1, 2, 3, 4, 5]
    assert flatten_list_once([]) == []
    assert flatten_list_once([[[1, 2]], 3]) == [[1, 2], 3]
from app import parse_input, compare_lists


def test_parse_input_empty_string():
    assert parse_input("") == []


def test_parse_input_whitespace_only():
    assert parse_input("   \n  \n ") == []


def test_parse_input_newline_separated():
    text = "apple\nbanana\norange"
    assert parse_input(text) == ["apple", "banana", "orange"]


def test_parse_input_comma_separated():
    text = "apple, banana, orange"
    assert parse_input(text) == ["apple", "banana", "orange"]


def test_parse_input_mixed_separators():
    text = "apple, banana\norange,\ngrape"
    assert parse_input(text) == ["apple", "banana", "orange", "grape"]


def test_parse_input_removes_empty_values_and_trims_spaces():
    text = " apple , , banana \n\n orange "
    assert parse_input(text) == ["apple", "banana", "orange"]


def test_compare_lists_both_empty():
    result = compare_lists([], [])
    assert result == {
        "in_both": [],
        "only_in_list_1": [],
        "only_in_list_2": [],
    }


def test_compare_lists_no_overlap():
    result = compare_lists(["apple", "banana"], ["orange", "grape"])
    assert result == {
        "in_both": [],
        "only_in_list_1": ["apple", "banana"],
        "only_in_list_2": ["grape", "orange"],
    }


def test_compare_lists_partial_overlap():
    result = compare_lists(["apple", "banana", "orange"], ["banana", "orange", "grape"])
    assert result == {
        "in_both": ["banana", "orange"],
        "only_in_list_1": ["apple"],
        "only_in_list_2": ["grape"],
    }


def test_compare_lists_duplicates_are_ignored():
    result = compare_lists(
        ["apple", "apple", "banana", "banana"],
        ["banana", "banana", "grape", "grape"],
    )
    assert result == {
        "in_both": ["banana"],
        "only_in_list_1": ["apple"],
        "only_in_list_2": ["grape"],
    }


def test_compare_lists_identical_lists():
    result = compare_lists(["apple", "banana"], ["banana", "apple"])
    assert result == {
        "in_both": ["apple", "banana"],
        "only_in_list_1": [],
        "only_in_list_2": [],
    }


def test_compare_lists_one_side_empty():
    result = compare_lists(["apple", "banana"], [])
    assert result == {
        "in_both": [],
        "only_in_list_1": ["apple", "banana"],
        "only_in_list_2": [],
    }

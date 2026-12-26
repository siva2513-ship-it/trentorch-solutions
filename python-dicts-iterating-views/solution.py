from typing import Any


def sum_of_values(d: dict) -> int:
    """
    `d` maps keys to numbers. Return the sum of all values. An
    empty dictionary returns 0. Use values().
    """
    sum = 0
    for value in d.values():
        sum += value
    return sum 


def keys_with_max_value(d: dict) -> list:
    """
    `d` maps keys to numbers. Return a list of every key whose
    value equals the maximum value, in the dictionary's
    insertion order. An empty dictionary returns [].

    Example: keys_with_max_value(})
             -> 
    """
    if not d:
        return []
    maxv = max(d.values())
    return [k for k,value in d.items() if value==maxv]


def remove_where_value_below(d: dict, threshold: int) -> None:
    """
    Remove, in place, every entry of `d` whose value is less than
    `threshold`. Do not trigger a "changed size during
    iteration" error. Return nothing.
    """
    for key in list(d):
        if d[key]<threshold:
            del d[key]


def value_of(pair: tuple) -> Any:
    """Return the second element of a (key, value) tuple."""
    return pair[1] if len(pair) >= 2 else None

def items_by_value_desc(d: dict) -> list:
    """Return a list of (key, value) tuples ordered by value from largest to smallest.
    Entries with equal values appear in ascending key order.
    """
    by_key = sorted(d.items())
    return sorted(by_key, key=value_of, reverse=True)

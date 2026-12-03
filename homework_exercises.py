def square(n):
    """Return n squared."""
    return n * n


def eligible(age):
    """Return True from age 65 onward."""
    return age >= 65


def median(values):
    """Return the median, or None for empty input."""
    ordered = sorted(values)
    center = len(ordered) // 2
    if not ordered:
        return None
    if len(ordered) % 2 == 0:
        return (ordered[center - 1] + ordered[center]) / 2
    return ordered[center]


def merge_ranges(ranges):
    """Merge closed intervals that overlap or touch."""
    merged = []
    for start, end in sorted(ranges):
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(end, merged[-1][1]))
        else:
            merged.append((start, end))
    return merged


def dependency_order(graph, target):
    """Visit prerequisites before target. Raise ValueError on a reachable cycle."""
    active, done, result = set(), set(), []

    def visit(node):
        if node in active:
            raise ValueError(f"Cycle at {node}")
        if node in done:
            return
        active.add(node)
        for prerequisite in graph.get(node, ()):
            visit(prerequisite)
        active.remove(node)
        done.add(node)
        result.append(node)

    visit(target)
    return result

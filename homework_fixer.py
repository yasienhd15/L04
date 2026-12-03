def apply_report(source, reports):
    """Apply each reviewed replacement exactly once and validate Python syntax."""
    for entry in reports:
        old = entry['old']
        if not old or source.count(old) != 1:
            raise ValueError(f"Ambiguous fragment for {entry['function']}")
        source = source.replace(old, entry['replacement'], 1)
    compile(source, 'homework_exercises.py', 'exec')
    return source

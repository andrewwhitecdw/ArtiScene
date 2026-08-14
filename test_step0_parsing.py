def test_parse_comma_separated_reply():
    """Ensure trailing period, missing period, and whitespace are all handled."""
    cases = [
        ("lamp, pillow, book.", ["lamp", "pillow", "book"]),
        ("lamp, pillow, book", ["lamp", "pillow", "book"]),
        ("  lamp, pillow, book  ", ["lamp", "pillow", "book"]),
        ("lamp, pillow, book...", ["lamp", "pillow", "book"]),
    ]
    for reply, expected in cases:
        names = reply.strip().rstrip('.').split(', ')
        assert names == expected, f"failed for {reply!r}: got {names}"

if __name__ == "__main__":
    test_parse_comma_separated_reply()

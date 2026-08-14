def test_png_extension_filter_excludes_substring_matches():
    """Files whose names contain 'png' but do not end with '.png' must be skipped."""
    candidates = [
        '001_object.png',
        '002_object.png',
        'png_metadata.json',
        'png',
        'backup_png.bak',
    ]
    # Mimic the filter used in the inpaint and crop-classification loops.
    processed = [f for f in candidates if f.endswith('.png')]
    assert processed == ['001_object.png', '002_object.png']


if __name__ == '__main__':

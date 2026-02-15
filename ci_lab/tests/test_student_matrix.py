def test_src_imports():
    """Ensure src package imports successfully (basic CI smoke test)."""
    import src
    assert src is not None

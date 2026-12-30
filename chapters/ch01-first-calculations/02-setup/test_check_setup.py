def test_libraries_are_installed(run_script):
    assert "Everything is ready." in run_script("check_setup.py")

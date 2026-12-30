"""The scripts must run and print exactly what the book shows."""


def test_ex1_longest_collatz(run_script):
    assert run_script("ex1_longest_collatz.py").splitlines() == ["6171 takes 261 steps"]


def test_ex2_friendly(run_script):
    assert run_script("ex2_friendly.py").splitlines() == ["220 and 284"]


def test_ex3_goldbach(run_script):
    assert run_script("ex3_goldbach.py").splitlines() == [
        "[(3, 97), (11, 89), (17, 83), (29, 71), (41, 59), (47, 53)]"
    ]


def test_ex4_cube_root(run_script):
    assert run_script("ex4_cube_root.py").splitlines() == ["3.0 2.154435"]


def test_ex5_caesar(run_script):
    assert run_script("ex5_caesar.py").splitlines() == ["MATHS IS FUN"]

"""The scripts must run and print exactly what the book shows."""


def test_ex1_limit(run_script):
    assert run_script("ex1_limit.py").splitlines() == [
        "1 0.459698",
        "0.1 0.499583",
        "0.01 0.499996",
        "0.001 0.5",
        "1/2",
    ]


def test_ex2_horizontal(run_script):
    assert run_script("ex2_horizontal.py").splitlines() == ["12*x**2 - 2*x", "[0, 1/6]"]


def test_ex3_ball(run_script):
    assert run_script("ex3_ball.py").splitlines() == [
        "Top after 1.43 s, at 11.50 m",
        "Lands after 2.96 s at 15.0 m/s",
    ]


def test_ex4_fence(run_script):
    assert run_script("ex4_fence.py").splitlines() == ["30 m by 60 m, area 1800 m²"]


def test_ex5_step_size(run_script):
    assert run_script("ex5_step_size.py").splitlines() == [
        "step 0.1: distance from the top 0.00135",
        "step 0.45: distance from the top 1.89",
        "step 0.5: distance from the top 6.08e+03",
    ]

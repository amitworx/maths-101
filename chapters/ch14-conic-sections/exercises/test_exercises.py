"""The scripts must run and print exactly what the book shows."""


def test_ex1_rings(run_script):
    run_script("ex1_rings.py")  # draws a picture and prints nothing


def test_ex2_find_circle(run_script):
    assert run_script("ex2_find_circle.py").splitlines() == [
        "Centre (3, -2), radius 5.0"
    ]


def test_ex3_tunnel(run_script):
    assert run_script("ex3_tunnel.py").splitlines() == [
        "The tunnel is 3.82 m high at the truck's edge",
        "It fits, just!",
    ]


def test_ex4_halley(run_script):
    assert run_script("ex4_halley.py").splitlines() == [
        "Closest 0.59 AU, farthest 35.1 AU",
        "One orbit takes 75 years",
    ]


def test_ex5_family(run_script):
    run_script("ex5_family.py")  # draws a picture and prints nothing

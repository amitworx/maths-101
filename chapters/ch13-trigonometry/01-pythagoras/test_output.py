"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "500.0",
        "500.0",
        "You save 200 metres",
    ]


def test_proof(run_script):
    assert run_script("proof.py").splitlines() == [
        "big square:     49",
        "four triangles: 24.0",
        "what's left:    25.0 = 25",
    ]


def test_distance(run_script):
    assert run_script("distance.py").splitlines() == ["10.0", "5.59"]

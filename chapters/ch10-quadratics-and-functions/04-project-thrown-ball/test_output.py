"""The scripts must run and print exactly what the book shows."""


def test_main(run_script):
    assert run_script("main.py").splitlines() == [
        "15°: 20.4 m far, 1.4 m high",
        "30°: 35.3 m far, 5.1 m high",
        "45°: 40.8 m far, 10.2 m high",
        "60°: 35.3 m far, 15.3 m high",
        "75°: 20.4 m far, 19.0 m high",
    ]


def test_best_angle(run_script):
    assert run_script("best_angle.py").splitlines() == [
        "From 0 m up: 45.0° goes 40.8 m",
        "From 2 m up: 43.7° goes 42.7 m",
        "From 20 m up: 35.4° goes 57.4 m",
    ]

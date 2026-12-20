from algo_package import generators


def test_generator_reproducibility():
    res1 = generators.generate_random(10, seed=42)
    res2 = generators.generate_random(10, seed=42)
    assert res1 == res2

    res3 = generators.generate_duplicates(10, seed=99)
    res4 = generators.generate_duplicates(10, seed=99)
    assert res3 == res4
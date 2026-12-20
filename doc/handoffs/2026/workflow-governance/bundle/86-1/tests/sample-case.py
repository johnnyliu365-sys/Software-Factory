from src.sample import greeting


def test_the_greeting_names_the_reader() -> None:
    assert greeting("Ann") == "Hello, Ann."

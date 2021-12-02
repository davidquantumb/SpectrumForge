from spectrumforge.generator import generate_project


def test_structure_is_consistent():
    idea = generate_project(seed=202112)
    assert idea["title"]
    assert idea["flavor"] in {"web2", "web3"}
    assert idea["stack"].count("+") == 2
    assert isinstance(idea["roadmap"], list)
    assert len(idea["roadmap"]) == 3


def test_seed_reproducible():
    first = generate_project(seed=555)
    second = generate_project(seed=555)
    assert first == second

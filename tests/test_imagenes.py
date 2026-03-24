"""Autograding script."""

# pylint: disable=broad-exception-raised



def test_plugboard():

    mapping = make_plugboard(seed=42, n=13)

    assert len(mapping) == len(LETTERS)
    assert set(mapping) == set(LETTERS)
    assert mapping != LETTERS

    for letter in LETTERS:
        mapped_letter = apply_plugboard(letter, mapping)
        assert apply_plugboard(mapped_letter, mapping) == letter

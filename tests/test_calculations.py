import pytest

from calculations import (
    sum_squares_range,
    create_chunks,
    calculate_serial,
    calculate_parallel,
    expected_result
)


def test_sum_squares_range():
    assert sum_squares_range(1, 4) == 14
    assert sum_squares_range(1, 11) == 385


def test_zero():
    chunks = create_chunks(0, 4)

    assert sum(calculate_serial(chunks)) == 0


def test_negative_input():
    with pytest.raises(ValueError):
        create_chunks(-1, 4)


def test_invalid_chunk_count():
    with pytest.raises(ValueError):
        create_chunks(100, 0)


def test_chunks():
    chunks = create_chunks(100, 4)

    assert chunks == [
        (1, 26),
        (26, 51),
        (51, 76),
        (76, 101)
    ]


@pytest.mark.parametrize("n", [0, 1, 10, 100, 103])
def test_serial(n):
    chunks = create_chunks(n, 4)

    assert sum(calculate_serial(chunks)) == expected_result(n)


@pytest.mark.parametrize("workers", [1, 2, 4])
def test_parallel(workers):
    chunks = create_chunks(103, 8)

    serial = sum(calculate_serial(chunks))
    parallel = sum(calculate_parallel(chunks, workers))

    assert serial == parallel
    assert parallel == expected_result(103)

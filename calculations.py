from multiprocessing import Pool


def sum_squares_range(start: int, end: int) -> int:
    total = 0

    for i in range(start, end):
        total += i * i

    return total


def create_chunks(n: int, chunk_count: int) -> list:
    if n < 0:
        raise ValueError("n must be non-negative")

    if chunk_count < 1:
        raise ValueError("chunk_count must be positive")

    chunks = []

    for i in range(chunk_count):
        start = 1 + n * i // chunk_count
        end = 1 + n * (i + 1) // chunk_count

        chunks.append((start, end))

    return chunks


def calculate_serial(chunks: list) -> list:
    return [
        sum_squares_range(start, end)
        for start, end in chunks
    ]


def calculate_parallel(chunks: list, workers: int) -> list:
    if workers < 1:
        raise ValueError("workers must be positive")

    with Pool(processes=workers) as pool:
        results = pool.starmap(
            sum_squares_range,
            chunks
        )

    return results


def expected_result(n: int) -> int:
    return n * (n + 1) * (2 * n + 1) // 6

"""Replay generated fuzzing corpus for coverage collection."""

from pathlib import Path

from fuzz_data_parser import TestOneInput as test_parser
from fuzz_statistics import TestOneInput as test_statistics
from fuzz_validator import TestOneInput as test_validator


def replay_corpus(directory, test_function):
    """Replay all generated inputs from a corpus directory."""

    corpus_path = Path(directory)

    if not corpus_path.is_dir():
        raise FileNotFoundError(f"Corpus directory not found: {directory}")

    count = 0

    for file_path in sorted(corpus_path.iterdir()):
        if file_path.is_file():
            data = file_path.read_bytes()
            test_function(data)
            count += 1

    if count == 0:
        raise RuntimeError(f"Empty corpus: {directory}")

    print(f"{directory}: {count} inputs replayed")

    return count


def main():
    """Replay all three fuzzing corpora."""

    print("=== Optical Measurement Corpus Replay ===")

    validator_count = replay_corpus(
        "corpus_validator",
        test_validator,
    )

    parser_count = replay_corpus(
        "corpus_parser",
        test_parser,
    )

    statistics_count = replay_corpus(
        "corpus_statistics",
        test_statistics,
    )

    total = validator_count + parser_count + statistics_count

    print(f"Validator inputs: {validator_count}")
    print(f"Parser inputs: {parser_count}")
    print(f"Statistics inputs: {statistics_count}")
    print(f"Total inputs: {total}")

    print("Corpus replay completed successfully.")


if __name__ == "__main__":
    main()

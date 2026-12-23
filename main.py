import os

TEXT = (
    "That navy sock is wedged in my drain-pump filter as evidence: "
    "you have not cleaned it since 2019, so I took a hostage you "
    "would actually miss."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT
    for marker in ("sock", "drain-pump filter", "hostage"):
        assert marker in TEXT, marker
    assert not TEXT.startswith(('"', "'"))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()

"""
main — the assembly layer.

The only file in the project that may import from all four layers.
Responsible for instantiating concrete implementations and wiring
them together via dependency injection.
"""


def main() -> None:
    print("ShopFast is starting up...")


if __name__ == "__main__":
    main()

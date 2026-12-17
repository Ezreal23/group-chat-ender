"""Write the one reply that ends any group-chat argument."""

import os

ENTRY = "Adding Mom to this chat in ten seconds unless someone types 'my bad' first."


def main() -> None:
    output_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

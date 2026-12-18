from cli import run
from storage import load


def main():
    try:
        manager = load()
    except (ValueError, KeyError) as error:
        print("Could not read safari_data.json:", error)
        return
    run(manager)


if __name__ == "__main__":
    main()
import logging

logging.basicConfig(level=logging.INFO)
logging.info("Program rezpoczal dzialanie")
logging.error("Blad krytyczny")


def test():
    try:
        return 1
    finally:
        print("To sie wykona")


# test()


try:
    int("abc")
except ValueError as e:
    raise RuntimeError("Blad konwersji") from e



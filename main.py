import os

LINE = 'We were on the hook until your coat pocket told us the spare under the mat was getting all the attention, so yes, this is a jealousy lock-in.'


def main():
    for directory in ("/output", "."):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt")


if __name__ == "__main__":
    main()

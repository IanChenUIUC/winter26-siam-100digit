def main():
    mask = [1] * (1 << 25)
    for i in range(2, 1 << 13):
        for j in range(2 * i, 1 << 25, i):
            mask[j] = 0
    print(sum(mask))


if __name__ == "__main__":
    main()

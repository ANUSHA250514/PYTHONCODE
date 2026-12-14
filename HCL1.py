retries = 7

while True:
    retries += 1

    if retries == 2:
        continue

    print("attempt", retries)

    if retries <= 3:
        break

print("done after", retries)

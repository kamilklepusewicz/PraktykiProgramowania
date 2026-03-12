def Add(numbers):
    if numbers == "":
        return 0
    numbers=numbers.replace("\n",",")
    if ",," in numbers:
        raise ValueError("Invalid format")

    nums = numbers.split(",")
    total=0
    for n in nums:
        if n == "":
            raise ValueError("Invalid format")
        total += int(n)

    return total
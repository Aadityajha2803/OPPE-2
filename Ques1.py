def count_positive_ignore_none(nums: list) -> int:
    count_positive = 0
    for i in nums:
        if i > 0 and i is not None:
            count_positive += 1
        else:
            count_positive = count_positive
    return count_positive
    
if __name__ == "__main__":
  raw = input(
      "Enter numbers separated by spaces (use 'None' for empty values): "
  )
  nums = [None if x == "None" else int(x) for x in raw.split()]
  print(count_positive_ignore_none(nums))
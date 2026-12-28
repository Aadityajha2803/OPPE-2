def add_middle_elems_to_ends_in_even_length_tuple(tup: tuple) -> tuple:
  mid = len(tup) // 2
  first_mid = tup[mid - 1]
  second_mid = tup[mid]
  remaining = tup[: mid - 1] + tup[mid + 1 :]
  return (first_mid,) + remaining + (second_mid,)

raw = input("Enter even number of items separated by spaces: ")
tup = tuple(raw.split())
print(add_middle_elems_to_ends_in_even_length_tuple(tup))

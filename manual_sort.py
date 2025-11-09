
def sort_dicts_manual(list_of_dicts, key, reverse=False):

  # We make a copy to avoid modifying the original list
  list_copy = list_of_dicts.copy()
  n = len(list_copy)
  
  # Basic bubble sort algorithm
  for i in range(n):
    # Flag to optimize if list is already sorted
    swapped = False
    for j in range(0, n - i - 1):
      # Compare the values of the specified key
      val1 = list_copy[j][key]
      val2 = list_copy[j + 1][key]
      
      # Determine comparison direction based on 'reverse' flag
      should_swap = False
      if not reverse and val1 > val2:
        should_swap = True
      elif reverse and val1 < val2:
        should_swap = True
        
      if should_swap:
        # Perform the swap
        list_copy[j], list_copy[j + 1] = list_copy[j + 1], list_copy[j]
        swapped = True
        
    if not swapped:
      # If no swaps occurred, the list is sorted
      break
      
  return list_copy

# --- Example Usage ---
if __name__ == "__main__":
  users = [
      {'name': 'Alice', 'age': 30},
      {'name': 'Bob', 'age': 25},
      {'name': 'Carol', 'age': 35}
  ]
  
  print("--- Manual Sort (by 'age') ---")
  sorted_users = sort_dicts_manual(users, 'age')
  print(sorted_users)
  
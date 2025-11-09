# --- AI-Suggested Code ---
# given a prompt like: "def sort_by_key(data, key):"

import operator

def sort_dicts_ai(list_of_dicts, key, reverse=False):
  """
  Sorts a list of dictionaries by a specific key using
  Python's built-in sorted() function and a lambda.
  """

  return sorted(list_of_dicts, key=lambda x: x[key], reverse=reverse)

# --- Example Usage ---
if __name__ == "__main__":
  users = [
      {'name': 'Alice', 'age': 30},
      {'name': 'Bob', 'age': 25},
      {'name': 'Carol', 'age': 35}
  ]
  
  print("--- AI Sort (by 'age') ---")
  sorted_users = sort_dicts_ai(users, 'age')
  print(sorted_users)
  
  print("\n--- AI Sort (by 'name') ---")
  sorted_users_name = sort_dicts_ai(users, 'name')
  print(sorted_users_name)
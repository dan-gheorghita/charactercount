# characterCount.py

**Character Count Analysis**

The provided Python code is designed to count the occurrences of each character in a given message. Here's a breakdown of what the code does:

1. **Initialization**:
	* An empty dictionary `count` is created to store the character counts.
2. **Iteration**:
	* The code iterates over each character in the `message` string using a `for` loop.
3. **Character Counting**:
	* For each character, the code checks if the character is already present in the `count` dictionary using the `setdefault()` method. If it's not present, the count is set to 0.
	* The count for the current character is then incremented by 1 using the expression `count[character] = count[character] + 1`.
4. **Result**:
	* Finally, the dictionary containing the character counts is printed to the console.

**Example Output**

For the given `message`, the output will
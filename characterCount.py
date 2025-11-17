message = 'It was a bright cold day in April, and the clocks were striking thirteen.'
# Initialize an empty dictionary to store character counts

count = {}

# Iterate over each character in the message
for character in message:
    # Set the default count to 0 if the character is not already in the dictionary
    count.setdefault(character, 0)
    # Increment the count for the current character
    count[character] = count[character] + 1

# Print the dictionary containing character counts
print(count)
# Python-Programming

## Two Sum Program

The [Two_Sum.py](Two_Sum.py) program finds two numbers that add up to the
target, then shows where they are in the list.

### How it works

1. `nums` contains the numbers, and `target` is the total we are looking for.
2. The program checks pairs of numbers in the list.
3. If a pair adds up to the target, the program returns their positions
   (called indices). Counting starts at `0`.
4. `Solution()` creates an object that can run the `twoSum` method.
5. The method checks the example list `[2, 7, 11, 15]` for the target `9`.
6. It finds `2 + 7 = 9`. Their indices are `0` and `1`, so `output` becomes
   `[0, 1]`.
7. The `print` lines display the list, target, and result.

### Example

For `nums = [2, 7, 11, 15]` and `target = 9`, the list positions are:

| Index | Number |
|---:|---:|
| 0 | 2 |
| 1 | 7 |
| 2 | 11 |
| 3 | 15 |

The program starts with the first number, `2`, and checks it with the next
number, `7`. Since `2 + 7 = 9`, the target is found. The program returns the
indices `[0, 1]`, because `2` is at index `0` and `7` is at index `1`. It then
prints those indices as the output.

Run the program with:

```bash
python Two_Sum.py
```

Output:

```text
Input: [2, 7, 11, 15]
Target: 9
Output: [0, 1]
```

## Add Two Numbers Program

The [Add two numbers.py](Add%20two%20numbers.py) program adds two numbers
represented by linked lists. Each node contains one digit, with the ones digit
first. For example, `342` is represented as `2 -> 4 -> 3`.

### How it works

1. `l1` and `l2` are the heads of the two input lists.
2. The program adds the digits in the current nodes along with any `carry`
   from the previous addition.
3. The ones digit of the total is added to the result list, and the tens digit
   becomes the next `carry`.
4. It advances through both lists until there are no digits or carry left.
5. It returns the result list, which also stores its digits in reverse order.

### Example

For `l1 = 2 -> 4 -> 3` and `l2 = 5 -> 6 -> 4`, the numbers are `342` and `465`.
Their sum is `807`, so the result list is `7 -> 0 -> 8`.

This solution expects `ListNode` to be provided by the environment (as it is
on coding challenge platforms); the file does not define a standalone
`ListNode` class or input/output example.

## Palindrome Program

The [palindrome.py](palindrome.py) program checks whether an integer reads the
same forwards and backwards. A palindrome is a value that remains the same
when its characters are reversed. For example, `121` is a palindrome, while
`123` is not.

### How it works

1. The `isPalindrome` method converts the input number to a string and stores
   it in `original`.
2. It builds `reverse` by adding each character to the beginning of the
   string. This reverses the characters.
3. It compares `original` with `reverse`. The method returns `True` if they
   match, and `False` otherwise.
4. The example creates a `Solution` object and checks `121`.

Run the program with:

```bash
python palindrome.py
```

Output:

```text
True
```

## Longest Common Prefix Program

The [Longest Common Prefix.py](Longest%20Common%20Prefix.py) program finds the
longest string that appears at the beginning of every word in a list.

### How it works

1. If the list is empty, the method returns an empty string.
2. It starts with the first word as the possible `prefix`.
3. For each remaining word, it checks whether that word starts with the
   current prefix using `startswith()`.
4. If it does not, the method removes the last character from the prefix and
   checks again. If no characters remain, it returns an empty string.
5. After checking every word, it returns the shared prefix.
6. The example runs the method with `["flower", "flow", "flight"]` and prints
   the result.

Run the program with:

```bash
python "Longest Common Prefix.py"
```

Output:

```text
Output: fl
```
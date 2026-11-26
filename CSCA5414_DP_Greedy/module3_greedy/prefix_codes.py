frequencies = {'A': 35, 'B': 25, 'C':20, 'D': 15, 'E': 5}

def remove_smallest(groups):
    """
    Find the group with the smallest frequency, remove it from the list,
    and return it.

    Input:
        groups: a list of groups. Each group is a list of two items:
                [total frequency, {letter: code so far}]
                Example: [[5, {'f': ''}], [9, {'e': ''}], [14, {'c': '0', 'b': '1'}]]

    Output:
        The group with the smallest frequency, e.g. [5, {'f': ''}].

    Note: this changes the list that was passed in (the group is taken out of it).
    If two groups tie, the one that appears first in the list is returned.
    """
    # start by assuming the first group is the smallest
    smallest_index = 0
    for i in range(len(groups)):
        if groups[i][0] < groups[smallest_index][0]:
            smallest_index = i

    # take it out of the list and hand it back
    return groups.pop(smallest_index)


def huffman(freqs):
    """
    Build a Huffman code: a prefix code that gives short codes to common
    letters and long codes to rare ones, so the encoded text is as short
    as possible.

    Input:
        freqs: a dictionary of {letter: how many times it appears}
               Example: {'a': 45, 'b': 13, 'c': 12, 'd': 16, 'e': 9, 'f': 5}
               Needs at least 2 letters.

    Output:
        A dictionary of {letter: its code as a string of 0s and 1s}
        Example: {'a': '0', 'c': '100', 'b': '101', 'f': '1100', 'e': '1101', 'd': '111'}

    How it works (same steps as the hand trace):
        1. Start with one group per letter. A group is
           [total frequency, {letter: code so far}], and every code starts empty.
        2. Take out the two groups with the smallest frequencies.
        3. Merge them: every letter in the first (left) group gets a "0" added
           to the front of its code, every letter in the second (right) group
           gets a "1". The merged group's frequency is the sum of the two.
        4. Put the merged group back and repeat from step 2 until only one
           group is left. Its dictionary holds the finished codes.

    Running time: this version searches the whole list for the smallest group
    each round, so it is about O(n^2) for n letters. The textbook version
    uses a min-heap to get O(n log n); the codes it builds are just as good.
    """
    # each group = [total frequency, {char: code so far}]
    groups = []
    for char in freqs:
        groups.append([freqs[char], {char: ""}])

    # step 2-4: keep merging the two smallest groups until one is left
    while len(groups) > 1:
        left = remove_smallest(groups)
        right = remove_smallest(groups)

        # merging puts both groups one level deeper in the tree,
        # so every letter's code gets one more bit in front
        new_codes = {}
        for char in left[1]:
            new_codes[char] = "0" + left[1][char]
        for char in right[1]:
            new_codes[char] = "1" + right[1][char]

        new_total = left[0] + right[0]
        groups.append([new_total, new_codes])

    # Only one group is left: its dictionary has every letter's final code.
    return groups[0][1]

def calculate_average_bits(freqs, huffman_code):
    total_freq = 0
    freq_by_size = 0

    for bit, binary in huffman_code:
        print(f"bit: {bit}, binary: {binary} ",)
        # for freq in freqs:
        #     total_freq = total_freq + freqs[freq]
        #     if freq[0] == bit[0]:
        #         freq_by_size = freqs[freq]*bit[1]
            
    print(f"total frequency: {total_freq}")

print(huffman(frequencies))
calculate_average_bits(frequencies, huffman(frequencies))

# Huffman Code

An implementation of Huffman coding algorithm in Python. 

## Example
Binary encoding (d = 2) the text "Hello":
```bash
Huffman code


Enter a text to encode: Hello
Enter d (for d-ary code): 2
Tree: [['a3', 'l', 'a4', 'o', 'H', 'e'], [('a2', 'a3'), ('a2', 'l'), ('a3', 'a4'), ('a3', 'o'), ('a4', 'H'), ('a4', 'e')]]
Code table: ['1', '01', '000', '001']
Char table: ['l', 'o', 'H', 'e']
Encoding...
Encoded text: 0000011101
```

## Limitations

- Decoding not implemented yet
- `parallelSort` is not optimized yet
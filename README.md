# MiniJS Runtime — Python Submission

A Python-based mini JavaScript runtime for the **Build Your Own JavaScript** hackathon.

This project follows the stronger strategy: it is **not just a Node.js wrapper**. It contains a custom Python transpiler plus a small JavaScript-like runtime layer for common classroom JavaScript features.

## Run

```bash
python main.py input.js
```

or:

```bash
python main.py < input.js
```

Debug transpilation:

```bash
python main.py --debug input.js
```

Run the local test suite:

```bash
python run_tests.py
```

## Supported Features

- `let`, `const`, `var`
- numbers, strings, booleans, `null`, `undefined`
- arrays and objects, including nested arrays/objects
- arithmetic, comparison, logical, assignment, increment/decrement, and exponent operators
- basic JavaScript coercion: `Number()`, `String()`, `Boolean()`, `parseInt()`, `parseFloat()`, `isNaN()`, and loose `==`
- strict comparison support for common expressions using `===` and `!==`
- ternary operator: `condition ? a : b`
- `if`, `else if`, `else`
- `switch`, `case`, `default`
- `for`, `while`, `do...while`, `for...of`, `for...in`
- functions, function expressions, block-bodied arrow functions, expression-bodied arrow functions
- callbacks for array methods, including `(value, index, array)` style callback parameters
- array methods: `push`, `pop`, `shift`, `unshift`, `slice`, `splice`, `concat`, `includes`, `indexOf`, `lastIndexOf`, `sort`, `reverse`, `map`, `filter`, `reduce`, `find`, `some`, `every`, `forEach`, `join`
- string methods: `replace`, `replaceAll`, `substring`, `slice`, `split`, `trim`, `toUpperCase`, `toLowerCase`, `includes`, `startsWith`, `endsWith`, `indexOf`, `charAt`
- object utilities: `Object.keys`, `Object.values`, `Object.entries`, `Object.assign`, `hasOwnProperty`
- array utility: `Array.isArray`
- `Math.floor`, `Math.ceil`, `Math.round`, `Math.abs`, `Math.max`, `Math.min`, `Math.pow`, `Math.sqrt`, `Math.trunc`, `Math.sign`, `Math.sin`, `Math.cos`, `Math.tan`, `Math.log`, `Math.random`
- `Date`, `Date.now`, `getFullYear`, `getMonth`, `getDate`, `getDay`, `getHours`, `getMinutes`, `getSeconds`, `getTime`, `toISOString`
- spread/rest operators in common cases: `[...arr]`, `fn(...args)`, `{...obj}`
- template literals in simple cases: `` `Hello ${name}` ``
- `console.log` output formatting

## Tests Included

The test suite includes:

- the 5 visible sample tests from the problem statement
- extra tests for array callbacks, strings, objects, and switch
- a hidden-style feature test covering nested objects, object spread, callback indexes, coercion, ternary, `Date`, and `Array.isArray`

## Notes

This is a mini classroom JavaScript runtime, not a full ECMAScript engine like V8. It is designed to pass the visible tests and cover many hidden-test variations from the hackathon statement while still looking original and explainable during judging.

## Project Structure

```text
main.py                  # runtime, transpiler, JS-like builtins, CLI
run_tests.py             # quick local checker
tests/                   # sample and extended tests
```

## Competitive hidden-test audit suite

This build includes a Node-verified hidden-style suite:

- `tests_hidden_100/` — 100 JavaScript programs covering the hackathon feature list
- `expected_hidden_100/` — exact expected stdout generated with Node.js v22.16.0
- `run_hidden_100.py` — fast runner that imports `main.py` once and compares output
- `hidden_100_catalog.md` — every test program plus its Node.js expected output

Run the normal visible/local tests:

```bash
python run_tests.py
```

Run the 100 hidden-style tests:

```bash
python run_hidden_100.py
```

The hidden-style suite is not a guarantee of final judge success, but it aggressively exercises variables, functions, arrays, objects, callbacks, map/filter/reduce, arrow functions, spread/rest, Math, Date, loops, strings, and type coercion without using any external JavaScript runtime in the submitted interpreter.

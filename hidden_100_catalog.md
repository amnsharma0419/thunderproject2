# 100 Node-verified hidden-test-style JavaScript programs

Expected outputs in this catalog were generated with Node.js v22.16.0.

## 001_variables_let_const.js

```js
let a = 2;
const b = 3;
let c;
console.log(a + b);
console.log(c);
```

Expected output:

```text
5
undefined
```

## 002_primitive_values.js

```js
console.log(typeof 5);
console.log(typeof "x");
console.log(typeof true);
console.log(null == undefined);
console.log(typeof undefined);
```

Expected output:

```text
number
string
boolean
true
undefined
```

## 003_string_concat_numbers.js

```js
console.log("a" + 1 + 2);
console.log(1 + 2 + "a");
console.log("5" - 2);
console.log("5" * "2");
```

Expected output:

```text
a12
3a
3
10
```

## 004_comparison_strict_loose.js

```js
console.log(5 == "5");
console.log(5 === "5");
console.log(null == undefined);
console.log(false == 0);
console.log(false === 0);
```

Expected output:

```text
true
false
true
true
false
```

## 005_logical_operand_values.js

```js
console.log("hello" || "fallback");
console.log(0 || "yes");
console.log("x" && "y");
console.log("" && "no");
```

Expected output:

```text
hello
yes
y

```

## 006_not_truthiness.js

```js
console.log(!0);
console.log(!"x");
console.log(!!"x");
console.log(!null);
```

Expected output:

```text
true
false
true
true
```

## 007_ternary_basic.js

```js
let score = 72;
console.log(score >= 60 ? "pass" : "fail");
console.log(score > 90 ? "A" : score > 70 ? "B" : "C");
```

Expected output:

```text
pass
B
```

## 008_unary_numbers.js

```js
console.log(+"5");
console.log(-"5");
console.log(Number("6") + 1);
console.log(String(7) + "x");
console.log(Boolean(0));
```

Expected output:

```text
5
-5
7
7x
false
```

## 009_parse_nan.js

```js
console.log(parseInt("42px"));
console.log(parseFloat("3.14abc"));
console.log(isNaN("abc"));
console.log(isNaN("5"));
```

Expected output:

```text
42
3.14
true
false
```

## 010_if_else_if.js

```js
let x = 10;
if (x < 5) {
  console.log("small");
} else if (x < 20) {
  console.log("medium");
} else {
  console.log("large");
}
```

Expected output:

```text
medium
```

## 011_switch_strict_default.js

```js
let x = 1;
switch (x) {
  case "1":
    console.log("bad");
    break;
  case 1:
    console.log("ok");
    break;
  default:
    console.log("default");
}
```

Expected output:

```text
ok
```

## 012_switch_fallthrough.js

```js
let x = 2;
let out = "";
switch (x) {
  case 1:
    out += "a";
  case 2:
    out += "b";
  case 3:
    out += "c";
    break;
  default:
    out += "d";
}
console.log(out);
```

Expected output:

```text
bc
```

## 013_while_loop.js

```js
let i = 0;
let sum = 0;
while (i < 5) {
  sum += i;
  i++;
}
console.log(sum);
```

Expected output:

```text
10
```

## 014_do_while_loop.js

```js
let i = 0;
let out = "";
do {
  out += i;
  i++;
} while (i < 3);
console.log(out);
```

Expected output:

```text
012
```

## 015_for_loop_continue_break.js

```js
let out = "";
for (let i = 0; i < 6; i++) {
  if (i === 1) continue;
  if (i === 4) break;
  out += i;
}
console.log(out);
```

Expected output:

```text
023
```

## 016_nested_loops.js

```js
let out = "";
for (let i = 1; i <= 3; i++) {
  for (let j = 1; j <= 2; j++) {
    out += i * j;
  }
}
console.log(out);
```

Expected output:

```text
122436
```

## 017_for_of_array.js

```js
let arr = [2, 4, 6];
let sum = 0;
for (let v of arr) {
  sum += v;
}
console.log(sum);
```

Expected output:

```text
12
```

## 018_for_of_string.js

```js
let out = "";
for (let ch of "abc") {
  out += ch.toUpperCase();
}
console.log(out);
```

Expected output:

```text
ABC
```

## 019_for_in_object_array.js

```js
let arr = ["a", "b", "c"];
let out = "";
for (let k in arr) {
  out += k;
}
let obj = {x: 1, y: 2};
for (let k in obj) {
  out += k;
}
console.log(out);
```

Expected output:

```text
012xy
```

## 020_array_index_length.js

```js
let arr = [10, 20];
arr[2] = 30;
console.log(arr.length);
console.log(arr[0] + arr[2]);
console.log(arr[9]);
```

Expected output:

```text
3
40
undefined
```

## 021_array_push_pop_shift_unshift.js

```js
let arr = [2, 3];
console.log(arr.unshift(1));
console.log(arr.push(4));
console.log(arr.shift());
console.log(arr.pop());
console.log(arr.join("-"));
```

Expected output:

```text
3
4
1
4
2-3
```

## 022_array_concat_includes_index.js

```js
let a = [1, 2];
let b = a.concat([3, 4], 5);
console.log(b.join(","));
console.log(b.includes(3));
console.log(b.indexOf(4));
console.log(b.lastIndexOf(2));
```

Expected output:

```text
1,2,3,4,5
true
3
1
```

## 023_array_sort_reverse.js

```js
let arr = [10, 2, 1];
console.log(arr.sort().join(","));
console.log(arr.reverse().join(","));
let nums = [10, 2, 1];
console.log(nums.sort((a, b) => a - b).join(","));
```

Expected output:

```text
1,10,2
2,10,1
1,2,10
```

## 024_array_join_null_undefined.js

```js
let arr = [1, null, undefined, 4];
console.log(arr.join("-"));
```

Expected output:

```text
1---4
```

## 025_array_map_arrow.js

```js
let arr = [1, 2, 3];
console.log(arr.map(x => x * 3).join(","));
```

Expected output:

```text
3,6,9
```

## 026_array_map_index.js

```js
let arr = [10, 10, 10];
console.log(arr.map((v, i) => v + i).join(","));
```

Expected output:

```text
10,11,12
```

## 027_array_filter.js

```js
let arr = [1, 2, 3, 4, 5];
console.log(arr.filter(x => x % 2 === 1).join(","));
```

Expected output:

```text
1,3,5
```

## 028_array_reduce.js

```js
let arr = [1, 2, 3, 4];
console.log(arr.reduce((a, b) => a + b, 10));
console.log(arr.reduce((a, b) => a * b));
```

Expected output:

```text
20
24
```

## 029_array_find_some_every.js

```js
let arr = [3, 5, 8, 9];
console.log(arr.find(x => x % 2 === 0));
console.log(arr.some(x => x > 8));
console.log(arr.every(x => x > 2));
```

Expected output:

```text
8
true
true
```

## 030_array_foreach_callback.js

```js
let arr = [1, 2, 3];
let sum = 0;
arr.forEach((v, i) => { sum += v + i; });
console.log(sum);
```

Expected output:

```text
9
```

## 031_array_is_array.js

```js
console.log(Array.isArray([1, 2]));
console.log(Array.isArray({0: "x"}));
```

Expected output:

```text
true
false
```

## 032_string_length_index.js

```js
let s = "hello";
console.log(s.length);
console.log(s[1]);
console.log(s[99]);
```

Expected output:

```text
5
e
undefined
```

## 033_string_case_trim.js

```js
let s = "  Hello Js  ";
console.log(s.trim().toLowerCase());
console.log(s.trim().toUpperCase());
```

Expected output:

```text
hello js
HELLO JS
```

## 034_string_includes_starts_ends_index.js

```js
let s = "javascript";
console.log(s.includes("script"));
console.log(s.startsWith("java"));
console.log(s.endsWith("pt"));
console.log(s.indexOf("a"));
```

Expected output:

```text
true
true
true
1
```

## 035_string_replace.js

```js
let s = "foo foo bar";
console.log(s.replace("foo", "baz"));
console.log(s.replaceAll("foo", "baz"));
```

Expected output:

```text
baz foo bar
baz baz bar
```

## 036_string_substring_slice.js

```js
let s = "abcdef";
console.log(s.substring(4, 1));
console.log(s.slice(1, 4));
console.log(s.slice(-3));
```

Expected output:

```text
bcd
bcd
def
```

## 037_string_split_join.js

```js
let s = "a,b,c";
console.log(s.split(",").join("|"));
console.log("abc".split("").join("-"));
```

Expected output:

```text
a|b|c
a-b-c
```

## 038_string_compare_numeric.js

```js
console.log("10" > 2);
console.log("10" < "2");
console.log("a" < "b");
```

Expected output:

```text
true
true
true
```

## 039_string_number_plus_order.js

```js
let x = "1";
console.log(x + 2 + 3);
console.log(2 + 3 + x);
```

Expected output:

```text
123
51
```

## 040_object_literal_access.js

```js
let obj = {a: 1, b: 2};
console.log(obj.a + obj["b"]);
obj.c = 5;
console.log(obj.c);
```

Expected output:

```text
3
5
```

## 041_object_shorthand.js

```js
let x = 7;
let obj = {x, y: 3};
console.log(obj.x + obj.y);
```

Expected output:

```text
10
```

## 042_object_keys_values_entries.js

```js
let obj = {a: 1, b: 2};
console.log(Object.keys(obj).join(","));
console.log(Object.values(obj).join(","));
console.log(Object.entries(obj).map(e => e.join(":" )).join(","));
```

Expected output:

```text
a,b
1,2
a:1,b:2
```

## 043_object_assign_spread.js

```js
let a = {x: 1};
let b = {y: 2, x: 3};
let c = Object.assign({}, a, b);
let d = {...a, z: 4};
console.log(c.x + c.y);
console.log(d.x + d.z);
```

Expected output:

```text
5
5
```

## 044_object_bracket_dynamic.js

```js
let key = "score";
let obj = {};
obj[key] = 42;
console.log(obj.score);
console.log(obj.hasOwnProperty("score"));
```

Expected output:

```text
42
true
```

## 045_nested_object_array.js

```js
let data = {users: [{name: "A", age: 2}, {name: "B", age: 3}]};
console.log(data.users[1].name);
console.log(data.users.map(u => u.age).reduce((a,b) => a + b, 0));
```

Expected output:

```text
B
5
```

## 046_object_reference_compare.js

```js
let a = {x: 1};
let b = a;
let c = {x: 1};
console.log(a === b);
console.log(a === c);
```

Expected output:

```text
true
false
```

## 047_delete_object_prop.js

```js
let obj = {a: 1, b: 2};
delete obj.a;
console.log(obj.a);
console.log(Object.keys(obj).join(","));
```

Expected output:

```text
undefined
b
```

## 048_in_operator.js

```js
let obj = {a: 1};
console.log("a" in obj);
console.log("b" in obj);
```

Expected output:

```text
true
false
```

## 049_function_decl_hoist.js

```js
console.log(add(2, 3));
function add(a, b) {
  return a + b;
}
```

Expected output:

```text
5
```

## 050_function_expression.js

```js
let mul = function(a, b) {
  return a * b;
};
console.log(mul(4, 5));
```

Expected output:

```text
20
```

## 051_arrow_expression.js

```js
let square = x => x * x;
console.log(square(6));
```

Expected output:

```text
36
```

## 052_arrow_block_return.js

```js
let f = (x, y) => {
  return x + y;
};
console.log(f(3, 4));
```

Expected output:

```text
7
```

## 053_callback_function_arg.js

```js
function apply(x, fn) {
  return fn(x);
}
console.log(apply(5, n => n + 10));
```

Expected output:

```text
15
```

## 054_closure_counter.js

```js
function makeAdder(x) {
  return y => x + y;
}
let add5 = makeAdder(5);
console.log(add5(3));
```

Expected output:

```text
8
```

## 055_recursive_function.js

```js
function fact(n) {
  if (n <= 1) {
    return 1;
  }
  return n * fact(n - 1);
}
console.log(fact(5));
```

Expected output:

```text
120
```

## 056_rest_params.js

```js
function sum(...nums) {
  return nums.reduce((a, b) => a + b, 0);
}
console.log(sum(1, 2, 3, 4));
```

Expected output:

```text
10
```

## 057_spread_call.js

```js
function add(a, b, c) {
  return a + b + c;
}
let nums = [2, 3, 4];
console.log(add(...nums));
```

Expected output:

```text
9
```

## 058_default_params.js

```js
function greet(name = "guest") {
  return "hi " + name;
}
console.log(greet());
console.log(greet("Ada"));
```

Expected output:

```text
hi guest
hi Ada
```

## 059_callback_named_function.js

```js
function even(x) {
  return x % 2 === 0;
}
console.log([1,2,3,4].filter(even).join(","));
```

Expected output:

```text
2,4
```

## 060_return_object_array.js

```js
function make(x) {
  return {value: x, list: [x, x + 1]};
}
let r = make(3);
console.log(r.value + r.list[1]);
```

Expected output:

```text
7
```

## 061_math_basic.js

```js
console.log(Math.floor(3.9));
console.log(Math.ceil(3.1));
console.log(Math.round(2.5));
console.log(Math.abs(-7));
```

Expected output:

```text
3
4
3
7
```

## 062_math_min_max_pow_sqrt.js

```js
console.log(Math.max(1, 5, 3));
console.log(Math.min(1, 5, 3));
console.log(Math.pow(2, 5));
console.log(Math.sqrt(49));
```

Expected output:

```text
5
1
32
7
```

## 063_math_sign_trunc.js

```js
console.log(Math.sign(-5));
console.log(Math.sign(0));
console.log(Math.trunc(3.9));
console.log(Math.trunc(-3.9));
```

Expected output:

```text
-1
0
3
-3
```

## 064_math_constants.js

```js
console.log(Math.floor(Math.PI * 100));
console.log(Math.round(Math.E));
```

Expected output:

```text
314
3
```

## 065_math_random_range.js

```js
let r = Math.random();
console.log(typeof r);
console.log(r >= 0 && r < 1);
```

Expected output:

```text
number
true
```

## 066_date_components.js

```js
let d = new Date(2020, 0, 2, 3, 4, 5);
console.log(d.getFullYear());
console.log(d.getMonth());
console.log(d.getDate());
console.log(d.getHours() + ":" + d.getMinutes() + ":" + d.getSeconds());
```

Expected output:

```text
2020
0
2
3:4:5
```

## 067_date_month_overflow.js

```js
let d = new Date(2020, 12, 1);
console.log(d.getFullYear() + "-" + d.getMonth() + "-" + d.getDate());
```

Expected output:

```text
2021-0-1
```

## 068_date_day_time.js

```js
let d = new Date(2020, 5, 7);
console.log(d.getDay());
console.log(typeof d.getTime());
```

Expected output:

```text
0
number
```

## 069_date_iso_parse.js

```js
let d = new Date("2020-01-02T03:04:05.000Z");
console.log(d.getUTCFullYear ? "hasUTC" : "noUTC");
console.log(d.getFullYear());
```

Expected output:

```text
hasUTC
2020
```

## 070_array_spread_literal.js

```js
let a = [1, 2];
let b = [0, ...a, 3];
console.log(b.join(","));
```

Expected output:

```text
0,1,2,3
```

## 071_object_spread_override.js

```js
let a = {x: 1, y: 2};
let b = {...a, x: 9};
console.log(b.x + b.y);
```

Expected output:

```text
11
```

## 072_nested_spread_call.js

```js
function join3(a, b, c) {
  return a + "-" + b + "-" + c;
}
let arr = ["a", "b", "c"];
console.log(join3(...arr));
```

Expected output:

```text
a-b-c
```

## 073_compound_assignments.js

```js
let x = 5;
x += 3;
x *= 2;
x -= 4;
x /= 2;
console.log(x);
let s = "a";
s += "b";
console.log(s);
```

Expected output:

```text
6
ab
```

## 074_coercion_add_boolean_null.js

```js
console.log(true + 1);
console.log(false + 1);
console.log(null + 5);
console.log(undefined + 1);
```

Expected output:

```text
2
1
5
NaN
```

## 075_coercion_equality_weird.js

```js
console.log("" == 0);
console.log("0" == false);
console.log([] == "");
console.log([1] == 1);
```

Expected output:

```text
true
true
true
true
```

## 076_relational_strings_numbers.js

```js
console.log("2" > "10");
console.log("2" > 10);
console.log(null >= 0);
console.log(undefined > 0);
```

Expected output:

```text
true
false
true
false
```

## 077_typeof_function_object_array.js

```js
function f() {}
console.log(typeof f);
console.log(typeof {});
console.log(typeof []);
console.log(typeof null);
```

Expected output:

```text
function
object
object
object
```

## 078_semicolons_omitted.js

```js
let x = 1
let y = 2
console.log(x + y)
```

Expected output:

```text
3
```

## 079_multi_var_decl.js

```js
let a = 1, b = 2, c;
c = a + b;
console.log(c);
```

Expected output:

```text
3
```

## 080_nested_ternary_logical.js

```js
let a = 0;
let b = "";
let c = a || b || "fallback";
console.log(c === "fallback" ? "ok" : "bad");
```

Expected output:

```text
ok
```

## 081_reduce_objects.js

```js
let arr = [{n: 1}, {n: 2}, {n: 3}];
console.log(arr.reduce((sum, item) => sum + item.n, 0));
```

Expected output:

```text
6
```

## 082_filter_strings.js

```js
let words = ["a", "to", "cat", "dog"];
console.log(words.filter(w => w.length > 1).join("|"));
```

Expected output:

```text
to|cat|dog
```

## 083_map_object_values.js

```js
let users = [{name:"A"}, {name:"B"}];
console.log(users.map(u => u.name).join(""));
```

Expected output:

```text
AB
```

## 084_every_some_empty.js

```js
let arr = [];
console.log(arr.every(x => x > 0));
console.log(arr.some(x => x > 0));
```

Expected output:

```text
true
false
```

## 085_find_undefined.js

```js
let arr = [1, 3, 5];
console.log(arr.find(x => x % 2 === 0));
```

Expected output:

```text
undefined
```

## 086_sort_strings.js

```js
let arr = ["b", "aa", "a"];
console.log(arr.sort().join(","));
```

Expected output:

```text
a,aa,b
```

## 087_splice_insert_only.js

```js
let arr = [1, 4];
arr.splice(1, 0, 2, 3);
console.log(arr.join(","));
```

Expected output:

```text
1,2,3,4
```

## 088_substring_negative.js

```js
let s = "abcdef";
console.log(s.substring(-2, 3));
console.log(s.slice(-4, -1));
```

Expected output:

```text
abc
cde
```

## 089_object_entries_reduce.js

```js
let obj = {a: 2, b: 3};
let sum = Object.entries(obj).reduce((acc, entry) => acc + entry[1], 0);
console.log(sum);
```

Expected output:

```text
5
```

## 090_date_leap_overflow.js

```js
let d = new Date(2020, 1, 30);
console.log(d.getFullYear() + "-" + d.getMonth() + "-" + d.getDate());
```

Expected output:

```text
2020-2-1
```

## 091_math_nested_expression.js

```js
let x = Math.max(1, Math.min(10, 7));
console.log(x);
console.log(Math.floor(Math.sqrt(99)));
```

Expected output:

```text
7
9
```

## 092_callback_three_args.js

```js
let arr = [5, 6];
console.log(arr.map((v, i, a) => v + i + a.length).join(","));
```

Expected output:

```text
7,9
```

## 093_block_arrow_callback_return.js

```js
let arr = [1, 2, 3];
console.log(arr.map(x => { return x * 2; }).join(","));
```

Expected output:

```text
2,4,6
```

## 094_function_scope_shadow.js

```js
let x = 1;
function test() {
  let x = 2;
  return x;
}
console.log(test());
console.log(x);
```

Expected output:

```text
2
1
```

## 095_nested_function_call.js

```js
function outer(x) {
  function inner(y) {
    return y + 1;
  }
  return inner(x) * 2;
}
console.log(outer(4));
```

Expected output:

```text
10
```

## 096_string_forof_reduce_like.js

```js
let out = "";
for (let ch of "az") {
  out += ch.charAt(0);
}
console.log(out);
```

Expected output:

```text
az
```

## 097_array_holes_join.js

```js
let arr = Array(3);
arr[1] = "x";
console.log(arr.length);
console.log(arr.join("-"));
```

Expected output:

```text
3
-x-
```

## 098_assignment_in_expression.js

```js
let x = 1;
let y = (x = 5);
console.log(x);
console.log(y);
```

Expected output:

```text
5
5
```

## 099_parenthesized_expressions.js

```js
console.log((1 + 2) * 3);
console.log(("a" + "b").toUpperCase());
```

Expected output:

```text
9
AB
```

## 100_empty_function_return.js

```js
function f() {}
console.log(f());
```

Expected output:

```text
undefined
```


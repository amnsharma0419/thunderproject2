let x = "outer";
if (true) {
  let x = "inner";
  console.log(x);
}
console.log(x);

let a = 1;
let b = a++;
console.log(a + ":" + b);

let c = 1;
let d = ++c;
console.log(c + ":" + d);

let e = 3;
let f = e--;
console.log(e + ":" + f);

let g = 3;
let h = --g;
console.log(g + ":" + h);

let i = 99;
for (let i = 0; i < 3; i++) {}
console.log(i);

let value = 1;
{
  let value = 2;
  {
    let value = 3;
    console.log(value);
  }
  console.log(value);
}
console.log(value);

let funcs = [];
for (let j = 0; j < 3; j++) {
  funcs.push(() => j);
}
console.log(funcs[0]() + "," + funcs[1]() + "," + funcs[2]());

let {p, q} = {p: 3, q: 6};
console.log(p * q);

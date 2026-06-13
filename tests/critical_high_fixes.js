// Missing semicolons
let noSemiA = 1
let noSemiB = 2
console.log(noSemiA + noSemiB)

// function hoisting
console.log(hoistedAdd(4, 5));
function hoistedAdd(a, b) {
  return a + b;
}

// continue inside classic for must still run update
let continueOut = "";
for (let i = 0; i < 5; i++) {
  if (i % 2 === 0) {
    continue;
  }
  continueOut += i;
}
console.log(continueOut);

// switch strict matching, fallthrough, default before later case
let strictSwitch = 1;
switch (strictSwitch) {
  case "1":
    console.log("bad");
    break;
  default:
    console.log("strict-ok");
}

let fall = 2;
switch (fall) {
  case 1:
    console.log("one");
  case 2:
    console.log("two");
  case 3:
    console.log("three");
    break;
  default:
    console.log("default-bad");
}

let defaultBefore = 2;
switch (defaultBefore) {
  default:
    console.log("default-before-bad");
  case 2:
    console.log("default-before-ok");
    break;
}

// block-bodied arrow callbacks
let doubledBlock = [1, 2, 3].map(x => { return x * 2; });
console.log(doubledBlock.join(","));

// for...of strings and for...in arrays
let chars = "";
for (let ch of "ab") {
  chars += ch;
}
console.log(chars);

let keys = "";
for (let k in ["a", "b"]) {
  keys += k;
}
console.log(keys);

// logical operators preserve operand values, not just booleans
console.log("hello" || "fallback");
console.log(0 || "yes");
console.log("x" && "y");

// rest parameter must behave like an array, and spread must expand call args
function sumRest(...nums) {
  return nums.reduce((acc, value) => acc + value, 0);
}
console.log(sumRest(...[1, 2, 3, 4]));

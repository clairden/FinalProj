from Code.lexer import tokenize
from Code.parser import parse, String, BinOp, Declaration, ParseError
from run_event import run


# Positive Test 1 - String literal
source = 'let x = "Hello";'
tree = parse(tokenize(source))


assert isinstance(tree.statements[0].expr, String)
assert run(source).resolve("x").value == "Hello"
print("[PASS] String literal")
#Expected result: Hello


# Positive Test 2 - String concatenation
source = 'let x = "Hello" + "World";'
tree = parse(tokenize(source))

assert isinstance(tree.statements[0].expr, BinOp)
assert tree.statements[0].expr.op == "+"
assert run(source).resolve("x").value == "HelloWorld"
print("[PASS] String concatenation")
#Expected Result: HelloWorld


# Positive Test 3 - Empty string concatenation
source = 'let x = "" + "Hello";'
tree = parse(tokenize(source))

assert isinstance(tree.statements[0].expr, BinOp)
assert tree.statements[0].expr.left.value == ""
assert run(source).resolve("x").value == "Hello"
print("[PASS] Empty string concatenation")
#Expected Result: Hello


# Negative Test 1 - Missing operand
try:
    parse(tokenize('let x = "Hello" + ;'))
    raise AssertionError("Expected ParseError")
except ParseError:
    print("[PASS] Missing operand rejected")
#Expected Result: error


# Negative Test 2 - Missing operator
try:
    parse(tokenize('let x = "Hello" "World";'))
    raise AssertionError("Expected ParseError")
except ParseError:
    print("[PASS] Missing operator rejected")
#Expected Result: error


print("All extension tests passed!")
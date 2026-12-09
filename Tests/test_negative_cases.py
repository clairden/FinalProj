from lexer import LexError
from parser import ParseError, Number
from symtable import SemanticError, Environment
from parameters import Closure, FunctionDecl
from dispatcher import VTable, USIObject, dispatch
from run_event import run


# Test 1 - Invalid token
try:
    run("let x = @;")
    raise AssertionError("[FAIL] Invalid token accepted")
except LexError:
    print("[PASS] Invalid token - Lexer rejected")


# Test 2 - Invalid syntax
try:
    run("let x = 2 + ;")
    raise AssertionError("[FAIL] Invalid syntax accepted")
except ParseError:
    print("[PASS] Invalid syntax - Parser rejected")


# Test 3 - Undeclared variable
try:
    run("let x = y;")
    raise AssertionError("[FAIL] Undeclared variable accepted")
except SemanticError:
    print("[PASS] Undeclared variable - Symbol table rejected")


# Test 4 - Duplicate declaration
try:
    run("let x = 5; let x = 10;")
    raise AssertionError("[FAIL] Duplicate declaration accepted")
except SemanticError:
    print("[PASS] Duplicate declaration - Symbol table rejected")


# Test 5 - Wrong number of arguments
env = Environment()
function = FunctionDecl(["x"], Number(5, 1))
closure = Closure(function, env)

try:
    closure.call([], env)
    raise AssertionError("[FAIL] Wrong argument count accepted")
except TypeError:
    print("[PASS] Wrong argument count - Parameters rejected")


# Test 6 - Undefined method
table = VTable({}, "Animal")
obj = USIObject(table, {})

try:
    dispatch(obj, "speak", [], env)
    raise AssertionError("[FAIL] Undefined method accepted")
except AttributeError:
    print("[PASS] Undefined method - Dispatcher rejected")


# Test 7 - Missing concatenation operand
try:
    run('let x = "Hello" + ;')
    raise AssertionError("[FAIL] Missing operand accepted")
except ParseError:
    print("[PASS] Missing operand - Parser rejected")


# Test 8 - Missing concatenation operator
try:
    run('let x = "Hello" "World";')
    raise AssertionError("[FAIL] Missing operator accepted")
except ParseError:
    print("[PASS] Missing operator - Parser rejected")


# Test 9 - Division by zero
try:
    run("let x = 1 / 0;")
    raise AssertionError("[FAIL] Division by zero accepted")
except ZeroDivisionError:
    print("[PASS] Division by zero - Evaluator rejected")


# Test 10 - Incompatible types
try:
    run('let x = "Hello" + 5;')
    raise AssertionError("[FAIL] Incompatible types accepted")
except TypeError:
    print("[PASS] Incompatible types - Evaluator rejected")


print("All negative tests passed!")
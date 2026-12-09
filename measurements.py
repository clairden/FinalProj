import sys
from pathlib import Path
import time

sys.path.insert(0, str(Path(__file__).resolve().parent / "Code"))

from lexer import tokenize
from parser import parse, Declaration, Assignment
from symtable import Environment, check_program
from parameters import Cell, evaluate, assign_through
from gc_heap import GCHeap
from channels import Channel, producer_consumer_driver


#Measure Lexer, Parser, and Evaluation
print("Python version:", sys.version)
print("\nInterpreter Measurements")

# Generate a program with 1000 assignments
source = "let x = 0;\n"

for i in range(1000):
    source += "x = x + 2 * 3;\n"

# Measure lexer
start = time.perf_counter()
tokens = tokenize(source)
lexer_time = time.perf_counter() - start

# Measure parser
start = time.perf_counter()
tree = parse(tokens)
parser_time = time.perf_counter() - start

# Check variable names
check_program(tree)

# Measure evaluation
runtime = Environment()

start = time.perf_counter()

for stmt in tree.statements:
    value = evaluate(stmt.expr, runtime)

    if isinstance(stmt, Declaration):
        runtime.define(stmt.name, Cell(value))
    elif isinstance(stmt, Assignment):
        assign_through(runtime, stmt.name, value)

evaluation_time = time.perf_counter() - start

print("Lexer time:", lexer_time, "seconds")
print("Parser time:", parser_time, "seconds")
print("Evaluation time:", evaluation_time, "seconds")
print("Final value:", runtime.resolve("x").value)




# Measure Garbage Collector
print("\nGarbage Collector Measurements")

heap = GCHeap()
handles = []

# Allocate 1000 objects
for i in range(1000):
    handles.append(heap.allocate(str(i)))

print("Peak live objects:", heap.live_count())

# Release all objects
for handle in handles:
    heap.decref(handle)

print("Remaining live objects:", heap.live_count())




#Measure Channel troughput
print("\nChannel Measurements")

heap = GCHeap()

capacity = 10
message_count = 10000

channel = Channel(capacity, heap)
values = list(range(message_count))

start = time.perf_counter()

delivered = producer_consumer_driver(
    heap, values, channel, num_consumers=1
)

elapsed = time.perf_counter() - start
throughput = len(delivered) / elapsed

print("Channel capacity:", capacity)
print("Messages sent:", message_count)
print("Messages delivered:", len(delivered))
print("Elapsed time:", elapsed, "seconds")
print("Throughput:", throughput, "messages/second")
print("Remaining live objects:", heap.live_count())

if len(delivered) != message_count or heap.live_count() != 0:
    raise RuntimeError("Channel workload failed")
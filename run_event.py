import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "Code"))

from lexer import tokenize
from parser import parse, Declaration, Assignment
from symtable import Environment, check_program
from parameters import Cell, evaluate, assign_through

def run(source): 
    tree = parse(tokenize(source)) 
    check_program(tree) 
    runtime = Environment() 
    for stmt in tree.statements: 
        if not isinstance(stmt, (Declaration, Assignment)): 
            raise TypeError( 
                f"Unsupported statement: {type(stmt).__name__}" 
            ) 
        value = evaluate(stmt.expr, runtime) 
        if isinstance(stmt, Declaration): 
            runtime.define(stmt.name, Cell(value)) 
        elif isinstance(stmt, Assignment): 
            assign_through(runtime, stmt.name, value) 
    return runtime 

if __name__ == "__main__":
    filename = sys.argv[1]
    source = Path(filename).read_text(encoding="utf-8")
    runtime = run(source)

    output_name = sys.argv[2] if len(sys.argv) > 2 else "attendees"

    print(f"{output_name} = {runtime.resolve(output_name).value}")
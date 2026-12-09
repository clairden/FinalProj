### made with Python verion 3.14.3
#

to run test files, enter the following commands into a powershell window in the root directory file path:

### Original PA Tests (PA1-PA10)

```powershell
python Tests/validate_bnf.py Code/usilang.bnf
python Tests/test_lexer.py
python Tests/test_parser.py
python Tests/test_symtable.py
python Tests/test_scope_resolver.py
python Tests/test_frames.py
python Tests/test_parameters.py
python Tests/test_dispatcher.py
python Tests/test_gc.py
python Tests/test_channels.py
```

### Core Pipeline Tests

```powershell
python run_event.py Examples/event.txt
python run_event.py Examples/event_five.txt
```

Expected results:
- event.txt: attendees = 15
- event_five.txt: attendees = 23

### String Concatenation Extension Tests

```powershell
python Tests/test_extended_parser.py
python run_event.py Examples/strings.txt message
```

Expected result: message = Pinto will Give me an A!

### Negative Tests

```powershell
python Tests/test_negative_cases.py
```

### CLI Error Handling and Exit Code Verification

```powershell
python run_event.py Examples/event.txt
$LASTEXITCODE

python run_event.py Examples/bad_token.txt
$LASTEXITCODE

python run_event.py Examples/bad_syntax.txt
$LASTEXITCODE

python run_event.py Examples/bad_name.txt
$LASTEXITCODE

python run_event.py Examples/zero_divide.txt
$LASTEXITCODE
```

Valid programs should return an exit code of 0.
Invalid programs should return 
an exit code of 1.



#


### Custom Extension Implementation

For my custom implementation, I added string concatenation. With this, you can use the + operand to concatenate strings together inside quotation marks.

Example
```
let first = "Pinto will";
let second = "Give me an A";
let final = first + second;
print(final);
#result = Pinto will Give me an A
```


#



### Performance Measurements

```powershell
python measurements.py
```



```Measurement Results:
Interpreter Measurements
Lexer time: 0.008996800053864717 seconds
Parser time: 0.005093100015074015 seconds
Evaluation time: 0.0026547000743448734 seconds
Final value: 6000

Garbage Collector Measurements
Peak live objects: 1000
Remaining live objects: 0

Channel Measurements
Channel capacity: 10
Messages sent: 10000
Messages delivered: 10000
Elapsed time: 0.039553199894726276 seconds
Throughput: 252824.04525084517 messages/second
Remaining live objects: 0
```

Based on these results, the lexer shows to be the largest runtime bottleneck at 8.9ms compared to 5ms and 2.6ms on the parser adn evaluation time respectively
Everything runs as intended, there are no remaining objects in the garbage collector or channels

#



AI USAGE NOTE:
ChatGPT was used for help with debugging, running error tests, and creating readme document

Stackoverflow.com, Geeksforgeeks.org, and other sites were used in researching methods for implementing testing functions and custom implementation addition.



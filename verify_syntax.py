import py_compile
import sys

files_to_check = [
    r"c:\Users\eduar\Projetos\Task Traker\gui_main.py",
    r"c:\Users\eduar\Projetos\Task Traker\task_manager.py"
]

all_ok = True
for file in files_to_check:
    try:
        py_compile.compile(file, doraise=True)
        print(f"✓ {file} - OK")
    except py_compile.PyCompileError as e:
        print(f"✗ {file} - ERROR: {e}")
        all_ok = False

if all_ok:
    print("\n✓ All files compiled successfully!")
else:
    print("\n✗ Some files have syntax errors")
    sys.exit(1)

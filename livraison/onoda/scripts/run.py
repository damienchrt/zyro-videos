import sys, runpy
sys.argv = ['x', '--'] + sys.argv[1:]
runpy.run_path('/tmp/on/tools/orend.py')

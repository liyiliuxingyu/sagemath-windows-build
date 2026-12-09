import json, subprocess, sys
sys.path.insert(0, r"D:\sn\singular-port")
subprocess.run([sys.executable, r"D:\sn\singular-port\make_classification.py"], check=False)
subprocess.run([sys.executable, r"D:\sn\singular-port\regen_t18_report.py"], check=False)

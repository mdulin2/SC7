#!/usr/bin/python3

import json
import tempfile
import os
import subprocess
import time

# Get input JSON from user
json_input = input("Enter your purchase order JSON: ")

# Create temp file and write JSON
temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.json')
temp_file.write(json_input.encode())
temp_file.close()

# Call Go binary first
print("Verifying JSON with Go code...")
time.sleep(0.5)
go_result = subprocess.run(['/app/parser_go', temp_file.name], capture_output=True)
print(go_result.stdout.decode('utf-8'))
# Only proceed to Rust if Go succeeds
if go_result.returncode == 0:
    time.sleep(0.5)
    print("Go verification program succeeded... Executing Rust for usage.")
    time.sleep(1)
    rust_result = subprocess.run(['/app/parser_rust', temp_file.name], capture_output=True)
    print(rust_result.stdout.decode())
else:
    time.sleep(0.5)
    print("Program failed. Exiting...")

# Clean up
os.unlink(temp_file.name)

#!/bin/bash
curl --version
if [ $? -eq 0 ]; then
    echo "Hello World"
    exit 0
else
    echo "FAIL: Text not found"
    exit 1
fi
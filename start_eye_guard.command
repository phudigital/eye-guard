#!/bin/bash
cd "$(dirname "$0")"

# Kiểm tra xem venv có tồn tại không, nếu không thì dùng python3 hệ thống
if [ -f "./venv/bin/python" ]; then
    PYTHON_CMD="./venv/bin/python"
else
    PYTHON_CMD="python3"
fi

# Chạy ứng dụng ngầm
$PYTHON_CMD eye_guard.py &

echo "EyeGuard đã được khởi động!"
echo "Ứng dụng sẽ chạy ngầm."
echo "Để tắt ứng dụng, hãy chạy file 'stop_eye_guard.command'."
